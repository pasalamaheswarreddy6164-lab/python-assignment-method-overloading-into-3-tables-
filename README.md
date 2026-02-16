# Multi-Source Payer Loader

## Problem Understanding

In healthcare systems, claim data comes from different insurance providers (payers) such as Anthem and Cigna. Each payer’s data needs to be loaded into a specific target table.

This project builds a Python command-line tool that can:

* Accept claim data from a CSV file or manual input
* Add an ingestion timestamp during processing
* Apply simple payer-specific logic to the data
* Load data into the correct Snowflake table based on payer name
* Display a preview of the processed data in the terminal

The tool is designed to be flexible, reusable, and similar to a real Data Engineering pipeline.

## Input Data Fields

Each record contains:

* member_id
* claim_id
* claim_amount
* service_date
* payer_name

During processing, a new field is added:

* ingestion_timestamp

## Supported Payers

* Anthem → Loads into ANTHEM_TABLE
* Cigna → Loads into CIGNA_TABLE
* Manual → Loads into GENERIC_CLAIMS

## Goal

The goal of this project is to demonstrate:

* Command-line argument handling using argparse
* Data processing using Pandas
* Basic Object-Oriented Programming concepts
* Handling multiple input sources (file and manual)
* Bulk loading data into Snowflake
* Clean and production-style Python scripting

This project simulates how real-world data pipelines ingest, transform, and load data from different providers into appropriate database tables.
