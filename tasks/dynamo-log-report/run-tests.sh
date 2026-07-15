#!/bin/bash

pytest /tests/test_outputs.py \
  --ctrf /app/test-results.json \
  -rA
