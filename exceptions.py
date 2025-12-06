class TermsOfServiceNotFoundException(Exception):  # pylint: disable=missing-class-docstring
    def __str__(self) -> str:
        return '利用規約に該当するHTMLが見つかりませんでした。'


class TermsOfServiceMultipleFoundException(Exception):  # pylint: disable=missing-class-docstring
    def __str__(self) -> str:
        return '利用規約に該当するHTMLが複数件見つかりました。'
