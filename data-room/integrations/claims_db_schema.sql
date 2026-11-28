-- Star Health Claims DB (simulated; PostgreSQL 14). Read replica available to MIS.
-- SIMULATED FOR TEACHING. Fictional schema. All money columns are USD.
-- Source of truth for claims, pre-authorisations, grievances and ombudsman cases.
-- Owner: Head of IT, Policy and Claims Systems. The policy master lives in the policy-admin system, not here.

CREATE TABLE policies_snapshot (
  policy_no            VARCHAR(12) PRIMARY KEY,         -- SH-P-NNNNNN
  product_code         CHAR(3) NOT NULL,                -- EHS | FFF | SYC | YPL | HRS | WWP | CRG | SGS | HDC | STM
  wording_version      VARCHAR(4),                      -- V1, V2, V3; copied weekly from policy admin; NULL for some pre-2021 policies
  uin                  VARCHAR(24),
  first_inception_date DATE,
  last_issue_or_renewal_date DATE,
  sum_insured_usd      NUMERIC(10,2),
  snapshot_date        DATE                             -- the weekly copy date; versions can be up to 7 days stale
);

CREATE TABLE hospitals (
  hospital_id          VARCHAR(10) PRIMARY KEY,         -- HSP-NNNN
  name                 TEXT NOT NULL,
  city                 TEXT,
  network_status       VARCHAR(12) DEFAULT 'network'    -- network | non_network | suspended
);

CREATE TABLE letter_templates (
  template_id          VARCHAR(16) PRIMARY KEY,         -- e.g. EHS-LTR-02
  product_code         CHAR(3) NOT NULL,
  cites_wording_version VARCHAR(4),                     -- the version whose clause text the template quotes; NOT validated against policy version
  clause_text_updated  DATE,
  last_reviewed        DATE                             -- set by hand
);

CREATE TABLE claims (
  claim_id             VARCHAR(14) PRIMARY KEY,         -- CLM-26-NNNNNN
  policy_no            VARCHAR(12) REFERENCES policies_snapshot(policy_no),
  member_id            VARCHAR(12),                     -- SH-M-NNNNNNN
  hospital_id          VARCHAR(10) REFERENCES hospitals(hospital_id),
  claim_type           VARCHAR(14) NOT NULL,            -- cashless | reimbursement
  admission_date       DATE,
  discharge_date       DATE,
  claimed_amount_usd   NUMERIC(12,2),
  approved_amount_usd  NUMERIC(12,2),
  deduction_usd        NUMERIC(12,2),
  decision             VARCHAR(16),                     -- approved | partial | denied | pending
  denial_reason_code   VARCHAR(40),                     -- free list; spelling varies (e.g. 'PED waiting', 'ped_waiting_period')
  wording_version_applied VARCHAR(4),                   -- CHOSEN BY THE PROCESSOR from a dropdown; defaults to latest version of the product; NOT derived from policies_snapshot. Can disagree with policy master.
  letter_template_id   VARCHAR(16) REFERENCES letter_templates(template_id),
  decided_at           TIMESTAMP,                       -- server time (IST), no timezone
  settled_at           TIMESTAMP,
  second_reviewer      VARCHAR(40)                      -- required only above USD 1,200
);
-- NOTE: some reimbursement claims have admission_date NULL (processor skipped it); infer from documents.

CREATE TABLE preauths (
  preauth_id           VARCHAR(12) PRIMARY KEY,         -- PA-26-NNNNN
  claim_id             VARCHAR(14) REFERENCES claims(claim_id),
  hospital_id          VARCHAR(10) REFERENCES hospitals(hospital_id),
  requested_at         TIMESTAMP,                       -- when the request is COMPLETE; may be later than first contact
  first_decision_at    TIMESTAMP,                       -- approve / reject / query raised
  final_auth_at        TIMESTAMP,                       -- discharge authorisation
  stage                VARCHAR(16)                      -- received | under_review | query_raised | approved | rejected | settled
);
-- First-decision TAT breach (1 h) = first_decision_at - requested_at > 60 minutes. End-to-end TAT = final_auth_at - requested_at (the MIS dashboard median). Discharge breach (3 h) = final_auth_at - discharge request > 180 minutes.
-- The discharge request time is not stored here; MIS takes it from the hospital portal log.

CREATE TABLE grievances (
  grievance_id         VARCHAR(12) PRIMARY KEY,         -- GRV-26-NNNNN
  claim_id             VARCHAR(14) REFERENCES claims(claim_id),
  received_at          TIMESTAMP,
  acknowledged_at      TIMESTAMP,
  resolved_at          TIMESTAMP,
  outcome              VARCHAR(20),                     -- overturned | upheld | rejected (not upheld) | withdrawn | pending (spelling and case vary in the export)
  reason_code          VARCHAR(40),                     -- wording_version_misapplied | waiting_period_misapplied | room_rent_calculation_error | document_requirement_excess | medical_necessity_reversed | agent_misinformation | procedural_delay_compensation | no_error_found | exclusion_applies | withdrawn_by_customer
  exgratia_usd         NUMERIC(10,2),
  overturned_value_usd NUMERIC(12,2)
);

CREATE TABLE ombudsman_cases (
  omb_id               VARCHAR(12) PRIMARY KEY,         -- OMB-26-NNNN
  grievance_id         VARCHAR(12) REFERENCES grievances(grievance_id),
  claim_id             VARCHAR(14) REFERENCES claims(claim_id),
  filed_at             DATE,
  award_usd            NUMERIC(10,2),                   -- complainant may seek compensation up to USD 53,608 (₹50 lakh)
  interest_usd         NUMERIC(10,2),
  award_paid_at        DATE
);

-- Known data-quality notes:
--  1. wording_version_applied and policies_snapshot.wording_version disagree on a share of claims; neither is audited.
--  2. letter_templates.cites_wording_version is not compared with claims.wording_version_applied when a letter is generated.
--  3. ~2% of policies have two snapshot rows during mid-year endorsements; use the row with the latest snapshot_date.
--  4. Money is stored in USD only.
