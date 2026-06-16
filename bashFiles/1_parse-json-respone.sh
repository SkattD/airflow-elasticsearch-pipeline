#!/bin/bash

LIST=(0 1 2 3 4 5 6 7 8 9)
OUTPUT_DIR=/opt/airflow/bashFiles/jsons
mkdir -p "$OUTPUT_DIR"

for i in "${LIST[@]}"
do
    echo "I'm writing the $i item ..."
    echo "##############################"
    curl -s -X POST -H "User-Agent:Chrome/133.0" https://www.sahamyab.com/guest/twiter/list?v=0.1 | jq ".items[$i]" > "$OUTPUT_DIR/$(date +%s).json"
    echo "Done for the $i item..."
    echo "##############################"
    sleep 5
done
   