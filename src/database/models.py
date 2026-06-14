from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()

class Campaign(Base):
    __tablename__ = "campaigns"

    id = Column(Integer, primary_key=True)
    platform = Column(String)  # Meta, TikTok
    external_id = Column(String, unique=True)
    name = Column(String)
    status = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    metrics = relationship("Metric", back_populates="campaign")

class Metric(Base):
    __tablename__ = "metrics"

    id = Column(Integer, primary_key=True)
    campaign_id = Column(Integer, ForeignKey("campaigns.id"))
    date = Column(DateTime, default=datetime.utcnow)
    spend = Column(Float)
    impressions = Column(Integer)
    clicks = Column(Integer)
    conversions = Column(Integer)

    campaign = relationship("Campaign", back_populates="metrics")
