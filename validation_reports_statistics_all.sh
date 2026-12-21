#!/bin/bash

# DB100k+
python src/validation_reports_statistics.py \
  --report-full data/DB100k+/validation-reports/validation_report_full_dataset.ttl \
  --report-train data/DB100k+/validation-reports/validation_report_train+schema_dataset.ttl \
  --report-train-val data/DB100k+/validation-reports/validation_report_train+val+schema_dataset.ttl \
  --test-triples data/DB100k+/cleaned-dataset/test2id.txt \
  --ent2id data/DB100k+/cleaned-dataset/pickle/ent2id.pkl \
  --rel2id data/DB100k+/cleaned-dataset/pickle/rel2id.pkl \
  --iri-map data/DB100k+/validation-reports/iri_map.pkl \
  --output-md data/DB100k+/validation-reports/reports_statistics.md \
  --output-violations-full data/DB100k+/validation-reports/violations_full.pkl \
  --output-violations-train data/DB100k+/validation-reports/violations_train.pkl \
  --output-violations-train-val data/DB100k+/validation-reports/violations_train+val.pkl \
  --output-test-triples-fixing data/DB100k+/validation-reports/test_triples_fixing.pkl \
  --output-test-triples-introducing data/DB100k+/validation-reports/test_triples_introducing.pkl

# NELL-995+
python src/validation_reports_statistics.py \
  --report-full data/NELL-995+/validation-reports/validation_report_full_dataset.ttl \
  --report-train data/NELL-995+/validation-reports/validation_report_train+schema_dataset.ttl \
  --report-train-val data/NELL-995+/validation-reports/validation_report_train+val+schema_dataset.ttl \
  --test-triples data/NELL-995+/cleaned-dataset/test2id.txt \
  --ent2id data/NELL-995+/cleaned-dataset/pickle/ent2id.pkl \
  --rel2id data/NELL-995+/cleaned-dataset/pickle/rel2id.pkl \
  --iri-map data/NELL-995+/validation-reports/iri_map.pkl \
  --output-md data/NELL-995+/validation-reports/reports_statistics.md \
  --output-violations-full data/NELL-995+/validation-reports/violations_full.pkl \
  --output-violations-train data/NELL-995+/validation-reports/violations_train.pkl \
  --output-violations-train-val data/NELL-995+/validation-reports/violations_train+val.pkl \
  --output-test-triples-fixing data/NELL-995+/validation-reports/test_triples_fixing.pkl \
  --output-test-triples-introducing data/NELL-995+/validation-reports/test_triples_introducing.pkl

# YAGO3-10+
python src/validation_reports_statistics.py \
  --report-full data/YAGO3-10+/validation-reports/validation_report_full_dataset.ttl \
  --report-train data/YAGO3-10+/validation-reports/validation_report_train+schema_dataset.ttl \
  --report-train-val data/YAGO3-10+/validation-reports/validation_report_train+val+schema_dataset.ttl \
  --test-triples data/YAGO3-10+/cleaned-dataset/test2id.txt \
  --ent2id data/YAGO3-10+/cleaned-dataset/pickle/ent2id.pkl \
  --rel2id data/YAGO3-10+/cleaned-dataset/pickle/rel2id.pkl \
  --iri-map data/YAGO3-10+/validation-reports/iri_map.pkl \
  --output-md data/YAGO3-10+/validation-reports/reports_statistics.md \
  --output-violations-full data/YAGO3-10+/validation-reports/violations_full.pkl \
  --output-violations-train data/YAGO3-10+/validation-reports/violations_train.pkl \
  --output-violations-train-val data/YAGO3-10+/validation-reports/violations_train+val.pkl \
  --output-test-triples-fixing data/YAGO3-10+/validation-reports/test_triples_fixing.pkl \
  --output-test-triples-introducing data/YAGO3-10+/validation-reports/test_triples_introducing.pkl
