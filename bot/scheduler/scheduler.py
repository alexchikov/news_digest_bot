from apscheduler.triggers.cron import CronTrigger
from bot.utils.bot_instance import bot
from bot.summarizer.summarizer import summarize_user_news
from bot.utils.summary import strip_p_tags
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.jobstores.redis import RedisJobStore
from zoneinfo import ZoneInfo
from bot.cfg.config import Config
from datetime import datetime
import logging
import html


logging.basicConfig()
logging.getLogger('apscheduler').setLevel(logging.DEBUG)
aps_logger = logging.getLogger('apscheduler')
aps_logger.setLevel(logging.DEBUG)
aps_logger.propagate = True

cfg = Config()
scheduler: AsyncIOScheduler | None = None


def init_scheduler() -> AsyncIOScheduler:
    global scheduler
    if scheduler is not None:
        return scheduler

    jobstores = {
        "default": RedisJobStore(
            host=cfg.redis.host,
            port=cfg.redis.port,
            username=cfg.redis.user,
            password=cfg.redis.password,
            db=0,
        )
    }

    scheduler = AsyncIOScheduler(
        jobstores=jobstores,
        timezone=ZoneInfo("Europe/Moscow")
    )
    aps_logger.debug("[SCHEDULER] Initialized")
    return scheduler


async def start_scheduler():
    if scheduler is None:
        raise RuntimeError("Scheduler is not initialized")
    scheduler.start()
    aps_logger.debug("[SCHEDULER] Started")


async def send_news_job(user_id: int, sources: list[str]):
    now = datetime.now(ZoneInfo("Europe/Moscow"))
    aps_logger.debug(f"[JOB] Running for user {user_id} at {now}")

    try:
        summary = await summarize_user_news(sources, top_n=10)
        if not summary:
            await bot.send_message(user_id, "Сегодня нет новых новостей.")
            return

        news_list_text = "<b>Последние новости за сутки</b>:\n"

        for news in summary:
            title = html.escape(news["title"])
            summary_text = strip_p_tags(html.escape(news.get("summary", "")))
            link = html.escape(news.get("link", ""))

            news_list_text += (
                f"\n• <b>{title}</b>\n"
                f"{summary_text}\n"
                f"<a href=\"{link}\">Ссылка</a>\n"
            )

        await bot.send_message(user_id, news_list_text, parse_mode="html", disable_web_page_preview=True)

        aps_logger.debug(f"[JOB] Sent {len(summary)} news items to user {user_id}")

    except Exception as e:
        aps_logger.debug(f"[ERROR] Failed to send news: {e}")


def add_news_job(user_id: int, hour: int, minute: int, sources: list[str]):
    if scheduler is None:
        raise RuntimeError("Scheduler is not initialized! Call init_scheduler() first.")

    job_id = f"news_{user_id}"
    scheduler.add_job(
        func=send_news_job,
        trigger=CronTrigger(hour=hour, minute=minute, timezone=ZoneInfo("Europe/Moscow")),
        kwargs={"user_id": user_id, "sources": sources},
        id=job_id,
        replace_existing=True,
    )
    aps_logger.debug(f"[SCHEDULER] Job added for user {user_id} at {hour:02d}:{minute:02d}")
