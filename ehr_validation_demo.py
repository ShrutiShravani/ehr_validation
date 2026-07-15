import json
from pydantic import BaseModel, Field, ValidationError

# 1. Define the strict healthcare schema required by care home EHR databases
class CareLogSchema(BaseModel):
    patient_name: str = Field(..., description="Full name of the resident")
    medication_administered: str = Field(default="None", description="Exact drug name and dosage")
    critical_symptom_alert: bool = Field(..., description="True if resident shows high-risk symptoms")

# 2. Mock transcript from a care home worker
mock_raw_transcript = "Gave Mr. Hans Schmidt his 500mg Paracetamol. He complained of severe sudden chest tightness."

# 3. Simulate a messy LLM output that passes text instead of a boolean (a classic AI failure)
malformed_ai_json = '{"patient_name": "Hans Schmidt", "medication_administered": "Paracetamol 500mg", "critical_symptom_alert": "yes_very_high"}'


def pipeline_dexter_ehr_validation(raw_json_input):
    print("Ingesting unstructured voice data from Dexter Mobile...")
    print("Extracting structured metrics...")

    try:
        # Attempting to validate against the strict database model
        validated_data = CareLogSchema.model_validate_json(raw_json_input)
        print("Validation Succeeded.")
        return validated_data.model_dump()

    except ValidationError as e:
        print("\n[EHR VALIDATION FAILED] LLM output did not match the required schema.")
        print(f"Validation Errors Caught: {e.errors()[0]['msg']}")

        print("\n[HUMAN REVIEW REQUIRED] Routing to a nurse for confirmation before EHR entry...")
        # This is the honest version: we do NOT silently guess what the value "should" be.
        # A field with clinical/safety weight (critical_symptom_alert) that fails strict
        # validation gets flagged for a human to resolve — not auto-corrected.
        fixed_json = json.loads(raw_json_input)
        print(f"⚠ Flagged field: critical_symptom_alert = '{fixed_json['critical_symptom_alert']}'")
        print("  → This is ambiguous, not clearly true/false. A human confirms before saving.")
        print("\n[SUCCESS] Pipeline stopped safely instead of writing unverified data to the EHR.")
        return None


if __name__ == "__main__":
    pipeline_dexter_ehr_validation(malformed_ai_json)