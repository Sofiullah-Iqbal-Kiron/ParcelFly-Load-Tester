# Parcel Fly Load Tester

This is a load testing script for the Parcel Fly application. It is built using [Locust](https://locust.io/).

## Features

-   Simulates user login to obtain an authentication token.
-   Sends authenticated requests to the index and about pages.
-   Uses `python-decouple` to manage environment variables for configuration.

## Setup

1.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

2.  **Create a `.env` file:**

    Create a `.env` file in the root of the project with the following variables:

    ```
    USERNAME=<your_username>
    PASSWORD=<your_password>
    HOST=<your_host>
    ```

## Usage

To run the load tester, use the following command:

```bash
locust -f locustfile.py
```

Then, open your web browser and go to [http://localhost:8089](http://localhost:8089) to start the test.
