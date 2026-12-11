# 10 · HTTP and the web

Until now, everything you made stayed on your own workbench. In this module your work goes out the door: your programs start talking to other programs over the network.

First you learn how the web works, then you make Python ask other services for data, and finally you build your own small web service that your HTML and JavaScript can talk to. This is where two worlds meet: the Python you learned in this course and the HTML, CSS and JavaScript of web pages.

## What you will learn

- What clients, servers, requests and responses are, and how to read a URL.
- What the HTTP methods and status codes mean.
- How to fetch data from an API with the `requests` library.
- How to build your own API with Flask and call it from a web page.

## Lessons, in order

| # | Lesson | Time |
|---|---|---|
| 1 | [How the web works](01-how-the-web-works.md): clients, servers, URLs, requests, responses, status codes and JSON | about 60 minutes |
| 2 | [Calling APIs](02-calling-apis.md): asking other services for data with `requests` | about 60 minutes |
| 3 | [Building an API](03-building-an-api.md): your own web service with Flask, called from a web page | about 90 minutes |

The whole module takes about 3 to 4 hours. Split it into sessions of about an hour. The last lesson is the longest: take it slowly and type every example yourself.

## Before you start

- You know dictionaries, lists and JSON ([module 6](../06-data-structures/README.md)).
- You can create a project and add libraries with uv: `uv init`, `uv add`, `uv run` ([module 7](../07-organizing-code/03-uv-and-ruff.md)).
- You know how to handle errors with `try` and `except` ([module 7](../07-organizing-code/02-exceptions.md)).
- A little HTML and JavaScript helps in the last lesson. If you have never seen them, you can still copy the page and follow along.

## You are ready for the next module when you can...

- [ ] Explain, in your own words, what a client and a server are.
- [ ] Point to the scheme, host, path and query string in a URL.
- [ ] Say what the status codes 200, 201, 400, 404 and 500 mean.
- [ ] Use `requests.get` to fetch JSON from a public API and read a value from it.
- [ ] Run a Flask app on your computer and open it in the browser.
- [ ] Write a Flask route that returns JSON and another that receives JSON with `POST`.
- [ ] Call your own API from a web page using `fetch()`.

<!-- nav:start -->

---

[← Previous: SQLite from Python](../09-databases/02-sqlite.md) · [Index](../README.md) · [Next: How the web works →](01-how-the-web-works.md)

<!-- nav:end -->
