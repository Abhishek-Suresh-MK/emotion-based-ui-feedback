// static/js/page_tracker.js

fetch("/update_current_page", {
  method: "POST",
  headers: {
    "Content-Type": "text/plain"
  },
  body: window.location.pathname
});
