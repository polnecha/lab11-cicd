"""Small HTTP server for the CI/CD lab."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PORT = 8000


class TestMe:
    """Expose values checked by the unit tests."""

    def take_five(self):
        """Return five."""
        return 5

    def port(self):
        """Return the HTTP server port."""
        return PORT


def main():
    """Serve the application directory over HTTP."""
    handler = partial(SimpleHTTPRequestHandler, directory=str(Path(__file__).parent))
    with ThreadingHTTPServer(("0.0.0.0", PORT), handler) as server:
        server.serve_forever()


if __name__ == "__main__":
    main()
