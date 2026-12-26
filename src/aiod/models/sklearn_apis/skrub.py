"""skrub transformer packages."""

from aiod.models.apis import _ModelPkgSklearnEstimator


class AiodPkg__Skrub(_ModelPkgSklearnEstimator):
    """Index the skrub transformers that work without extra packages."""

    _tags = {
        "pkg_id": "__multiple",
        "python_dependencies": "skrub>=0.11.0",
        "pkg_pypi_name": "skrub",
        "object_types": ["transformer"],
    }

    _obj_dict = {
        "AggJoiner": "skrub.AggJoiner",
        "AggTarget": "skrub.AggTarget",
        "ApplyToCols": "skrub.ApplyToCols",
        "CatEncoder": "skrub.CatEncoder",
        "Cleaner": "skrub.Cleaner",
        "DatetimeEncoder": "skrub.DatetimeEncoder",
        "Drop": "skrub.Drop",
        "DropCols": "skrub.DropCols",
        "DropSimilar": "skrub.DropSimilar",
        "DropUninformative": "skrub.DropUninformative",
        "DurationToFloat": "skrub.DurationToFloat",
        "GapEncoder": "skrub.GapEncoder",
        "InterpolationJoiner": "skrub.InterpolationJoiner",
        "Joiner": "skrub.Joiner",
        "MinHashEncoder": "skrub.MinHashEncoder",
        "MultiAggJoiner": "skrub.MultiAggJoiner",
        "SelectCols": "skrub.SelectCols",
        "SessionEncoder": "skrub.SessionEncoder",
        "SimilarityEncoder": "skrub.SimilarityEncoder",
        "SquashingScaler": "skrub.SquashingScaler",
        "StringEncoder": "skrub.StringEncoder",
        "TableVectorizer": "skrub.TableVectorizer",
        "ToCategorical": "skrub.ToCategorical",
        "ToDatetime": "skrub.ToDatetime",
        "ToFloat": "skrub.ToFloat",
    }

    _type_of_objs = dict.fromkeys(_obj_dict, "transformer")
    _objs_by_type = {"transformer": list(_obj_dict)}


class AiodPkg__LLMEncoder(_ModelPkgSklearnEstimator):
    """Index LLMEncoder separately because it also needs sentence-transformers."""

    _tags = {
        "pkg_id": "LLMEncoder",
        "python_dependencies": ["skrub>=0.11.0", "sentence-transformers"],
        "pkg_pypi_name": "skrub",
        "object_types": ["transformer"],
    }

    _obj = "skrub.LLMEncoder"
