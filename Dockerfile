FROM python:3.12-slim
WORKDIR /app
COPY eu_upgrade/ ./eu_upgrade/
ENV PYTHONUNBUFFERED=1
RUN python3 -c "import eu_upgrade.kpi_frames"
EXPOSE 8501
CMD ["python3", "-m", "unittest", "discover", "-s", "eu_upgrade", "-t", "."]
