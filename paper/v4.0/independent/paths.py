"""Run the independent checks of the 079 and 082 certificate data."""

from paths_large import check_large
from paths_rims import check_rims
from paths_short import check_short
from trees import read_certificate


if __name__ == "__main__":
    check_short()
    data = read_certificate("082-piec-duze/duze.json.gz")
    check_large(data)
    check_rims(data["ring"])
