from pathlib import Path

from fhir_converter.renderers import (
    Stu3FhirRenderer,
)
from fhir_converter.utils import mkdir

templates_dir, sample_data_dir, data_out_dir = (
    Path("data/templates"),
    Path("data/sample"),
    Path("data/out"),
)
mkdir(data_out_dir)

stu3_sample_dir = sample_data_dir.joinpath("stu3")
stu3_data_out_dir = data_out_dir.joinpath("stu3")
mkdir(stu3_data_out_dir)

# Static / Dictonary loader
static_templates = {
    "RESULTS": """{
    "resourceType": "Bundle",
    "type": "batch",
    "entry": [ {% include 'Section/Result' %} ]
}"""
}

renderer = Stu3FhirRenderer()

print("\nRender the stu3 file to string")
from_file = stu3_sample_dir.joinpath("Observation.json")
with from_file.open() as fhir_in:
    print(renderer.render_fhir_string("Observation", fhir_in))
