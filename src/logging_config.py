import json
import logging


class JsonFormatter(logging.Formatter):
    def format(self, record):
        data = {
            "time": self.formatTime(record),
            "level": record.levelname,
            "message": record.getMessage(),
        }
        extra = getattr(record, "extra_data", None)
        if extra:
            data.update(extra)
        return json.dumps(data, ensure_ascii=False)


def setup_logging():
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())
    logger = logging.getLogger("app")
    logger.setLevel(logging.INFO)
    logger.handlers = [handler]
    return logger
