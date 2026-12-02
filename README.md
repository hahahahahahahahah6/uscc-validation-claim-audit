# Chinese tax-number claim audit

This offline static audit compares documented Chinese tax-number claims with Python source evidence. It judges call shapes, not registration or ownership. It requires Python 3.9 or later and uses only the standard library.

## Installation and usage

```sh
python3 -m pip install .
uscc-validation-claim-audit --version
uscc-validation-claim-audit audit . --json
python3 -m uscc_validation_claim_audit audit . --fail-on medium --ignore vendor
```

The audit reads root README and Markdown files below a docs directory, excluding fenced blocks. Inline code counts. It parses Python files without executing them. Production calls and test-only calls are distinguished; examples, fixtures, and docs are excluded from evidence. Repeated ignore options match relative path prefixes. The default threshold is high; medium also fails on test-only evidence. Exit status 0 means pass, 2 means a finding meets the threshold, and 1 indicates usage or I/O error. JSON and verbose output are available.

```text
documented-uscc-validation-claim-false
documented-no-uscc-validation-claim-false
```

The first finding means a positive claim lacks production evidence; test-only evidence lowers its severity to medium. The second means production evidence contradicts a negative claim.

The 18-character identifier has eight initial digits, followed by characters from a 31-character alphabet; the last character is a weighted mod-31 check digit. The library route recognizes calls to the Chinese module's validate and is_valid functions, including its VAT alias. Generic named calls also count. No network access is needed.

## Differentiation

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a Chinese tax number)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a Chinese tax number)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a Chinese tax number)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- extracting text from a PDF (the PDF-extraction family)
- generating a PDF (the PDF-generation family)
- merging PDFs (the PDF-merging family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a subscriber identity string is well-formed (the IMSI-validation family)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed handle-system string (the handle family)
- checking whether a string is a well-formed archival resource key (the ark family)
- checking whether a string is a well-formed preprint identifier string (the arxiv family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts an all-zero Chinese tax number without judging anything about it)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether a serial number passes the ISSN check digit (the issn family)
- checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
- checking whether a URL is well-formed (the url family)
- checking whether a string is a well-formed ror string (the ror family)
- checking whether a string is a well-formed virtual authority file identifier string (the viaf family)
- checking whether a string is a well-formed wikidata identifier string (the wikidata family)
- checking whether a string is a well-formed integrated authority file identifier string (the gnd family)
- checking whether a string is a well-formed software-heritage string (the swh family)
- checking whether a string is a well-formed openalex identifier string (the openalex family)
- checking whether a string is a well-formed name identifier string (the isni family)
- checking whether a library identifier string is well-formed (the isil family)
- checking whether a string is a well-formed text-content string (the istc family)
- checking whether a string is a well-formed science-resource string (the cstr family)
- checking whether a string is a well-formed research-resource string (the rrid family)
- checking whether a string is a well-formed uniform resource name string (the urn family)
- checking whether a string is a well-formed life science identifier string (the lsid family)
- checking whether a string is a well-formed ads bibliographic code string (the ads family)
- checking whether a string is a well-formed ascl identifier string (the ascl family)
- checking whether a string is a well-formed sha-1 digest string (the sha1 family)
- checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
- checking whether a barcode number string is well-formed (the ean family)
- checking whether a barcode number string is well-formed (the gtin family)
- checking whether a card number is well-formed (the credit-card family)
- checking whether an email address is well-formed (the email family)
- checking whether a phone number is well-formed (the phone family)
- checking whether a universally unique identifier string is well-formed (the uuid family)
- checking whether a string is a well-formed six-letter classification string (the cfi family)
- checking whether a creditor-reference string is well-formed (the creditor-reference family)
- reading a classification string out of a document (the classification-code-extraction family)
- looking a string up by its classification code (the classification-code-lookup family)
- assigning a new classification code to a string (the classification-code-assignment family)
- checking whether a string is a well-formed hal identifier string (the hal family)
- checking whether a currency code string is well-formed (the currency-code-validation family)
- checking whether a string is a well-formed UniProt accession string (the uniprot family)
- checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the Chinese tax number check is not Luhn at all, it is a weighted mod-31 check over a 31-character alphabet)
- checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about a Chinese tax number; vetoed in R321 as a thin duplicate of SIREN)
- checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about a Chinese tax number)
- checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from a Chinese tax number)
- checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about a Chinese tax number)
- checking whether a legal entity identifier string is well-formed (the LEI-validation family)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about a Chinese tax number)
- checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-digit identifier with a different check-digit algorithm at a different length, and judging one says nothing about a Chinese tax number on its own; NOT vetoed — a legitimate later-round candidate)
- checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family)
- checking whether a Polish personal identifier string is well-formed (the PESEL-validation family)
- checking whether a Dutch personal identifier string is well-formed (the BSN-validation family)
- checking whether a Swedish personal identity number string is well-formed (the personnummer-validation family)
- checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
- checking whether a Mexican personal identifier string is well-formed (the CURP-validation family — a CURP is an 18-character identifier, the same length as a Chinese tax number, but a different alphabet and a different check, and judging one says nothing about a Chinese tax number)
- checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
- checking whether a 9-digit Australian company number string is well-formed (the ACN-validation family — an ACN is a 9-digit identifier with a single mod-10 weighted check digit at the END, and judging one says nothing about a Chinese tax number; ACN shipped in R335)
- checking whether an 11-digit Australian business number string is well-formed (the ABN-validation family — an ABN is an 11-digit identifier with two mod-89 check digits at the FRONT, and judging one says nothing about a Chinese tax number; the ABN family shipped in R334)
- checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN is a 9-digit identifier with a different weighted check, and judging one says nothing about a Chinese tax number)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two mod-11 check digits at the END, a different length and a different check from a Chinese tax number; the CPF family is R322)
- checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT is an 8- or 9-character identifier with a mod-11 check digit that can be the letter K, a different length and a different check from a Chinese tax number; the RUT family shipped in R336)
- checking whether a Chilean national identification number string is well-formed (the RUN-validation family — the RUN is the same number as the RUT under another name, and stdnum.cl.run IS stdnum.cl.rut, so a standalone RUN family would re-audit the same route under a new name by the R240 precedent)
- naming a Dutch bank (the ABN-AMRO family — ABN AMRO is a bank whose name collides with the letters ABN; a bank name is not an identifier, and naming one says nothing about a Chinese tax number)
- checking whether a Chinese resident identity card number string is well-formed (the Chinese-resident-identity-card-validation family — a Chinese ID card is also 18 characters, but its first 17 characters must all be digits and its check character is a digit or X computed by an ISO 7064 mod-11-2 check, a different alphabet and a different check from a Chinese tax number)
- checking whether a Chinese organisation code string is well-formed on its own (the Chinese-organisation-code family — the organisation code is characters 9–17 of a Chinese tax number, a component with no check digit of its own, not a standalone identifier judgement)
- checking whether a Chinese VAT number string is well-formed (the Chinese-VAT-validation family — the Chinese VAT number is the same number as the Chinese tax number under another name, and stdnum.cn.vat IS stdnum.cn.uscc, so a standalone Chinese VAT family would re-audit the same route under a new name by the R240 precedent)
- checking whether a 12-digit Indian identifier string is well-formed (the Aadhaar-validation family — an Aadhaar is a 12-digit identifier with a Verhoeff check digit, a different length and a different check from a Chinese tax number; a later-round candidate from the country-ID vein)
- checking whether an 11-digit Turkish identity number string is well-formed (the TCKimlik-validation family — a Turkish identity number is an 11-digit identifier with a different check, a different length from a Chinese tax number; a later-round candidate from the country-ID vein)
- checking whether a 10- or 12-digit Russian tax number string is well-formed (the INN-validation family — a Russian tax number is a 10- or 12-digit identifier with a different check, a different length from a Chinese tax number; a later-round candidate from the country-ID vein)
- checking whether a Russian company registration number string is well-formed (the OGRN-validation family — an OGRN is a 13-digit identifier with a different check, a different length from a Chinese tax number; a later-round candidate from the country-ID vein)
- checking whether an 11-digit Croatian personal identifier string is well-formed (the OIB-validation family — an OIB is an 11-digit identifier with a mod-11 check, a different length from a Chinese tax number; a later-round candidate from the country-ID vein)
- checking whether an 11-digit Norwegian birth number string is well-formed (the fodselsnummer-validation family — a Norwegian birth number is an 11-digit date-based identifier with two check digits, a different length from a Chinese tax number; a later-round candidate from the country-ID vein)
- checking whether an 8-digit Danish company number string is well-formed (the CVR-validation family — a CVR number is an 8-digit identifier with a mod-11 check, a different length from a Chinese tax number; a later-round candidate from the country-ID vein)
- checking whether an 11-digit German tax identification number string is well-formed (the IdNr-validation family — a German tax ID is an 11-digit identifier with a different check, a different length from a Chinese tax number; a later-round candidate from the country-ID vein)
- checking whether an 11-character Finnish personal identity code string is well-formed (the HETU-validation family — a Finnish personal identity code is an 11-character date-based identifier with a mod-31 check character, a different shape from a Chinese tax number; a later-round candidate from the country-ID vein)
- checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — a Korean resident registration number is a 13-digit date-based identifier with a different check, a different length from a Chinese tax number; a later-round candidate from the country-ID vein)
- checking whether an 8-digit Ukrainian company identifier string is well-formed (the EDRPOU-validation family — an EDRPOU code is an 8-digit identifier with a different check, a different length from a Chinese tax number; a later-round candidate from the country-ID vein)
- checking whether an 11-digit Argentine tax identifier string is well-formed (the CUIT-validation family — a CUIT is an 11-digit identifier with a different check, a different length from a Chinese tax number; a later-round candidate from the country-ID vein)
- looking an entity up by its Chinese tax number (the record-lookup family)
- reading a Chinese tax number out of text or a document (the extraction family)
- generating a Chinese tax number (the generation family)

## Matched phrases

```text
validate uscc
validates uscc
validating uscc
uscc validation
uscc validations
uscc validator
uscc validation check
validate uscc number
validates uscc number
validating uscc number
uscc number validation
uscc number validator
uscc number check
check uscc number
verify uscc number
uscc number verification
uscc check
check uscc
checks uscc
checking uscc
uscc checker
verify uscc
verifies uscc
verifying uscc
uscc verification
uscc is valid
uscc is invalid
valid uscc
invalid uscc
uscc validity
uscc format validation
validate uscc format
uscc length validation
uscc character validation
is valid uscc
is uscc valid
uscc validation library
uscc validation function
uscc validation tool
uscc number is valid
valid uscc number
invalid uscc number
uscc number validity
validate uscc number format
uscc number format validation
uscc number validation check
checks uscc number
checking uscc number
verifies uscc number
verifying uscc number
no uscc validation
does not validate uscc
no uscc validator
no uscc validation check
does not support uscc validation
without uscc validation
uscc validation not supported
uscc validation not available
cannot validate uscc
cannot check uscc
does not check uscc
no uscc check
does not verify uscc
no uscc verification
uscc validation not implemented
does not validate uscc format
does not check uscc number
no uscc number validation
does not validate uscc number
no uscc number check
does not verify uscc number
no uscc number verification
does not validate uscc number format
cannot validate uscc number
```

## Documented matching hazards

```
validate uscc
```

The bare wording above is deliberately a USCCVALIDATION phrase: in tool docs it almost always names judging whether a Chinese tax-number string is a well-formed USCC. But the wording above can also name a manual step in a runbook (a pre-filing step), not code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
uscc validation
```

The bare wording above is deliberately a USCCVALIDATION phrase: in tool docs it almost always names judging whether a Chinese tax-number string is a well-formed USCC. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
uscc validator
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names a program which judges whether Chinese tax-number strings are well-formed USCCs. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
uscc check
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names judging whether a Chinese tax-number string is a well-formed USCC. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
check uscc
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names judging whether a Chinese tax-number string is a well-formed USCC. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
verify uscc
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names judging whether a Chinese tax-number string is a well-formed USCC. But the wording above can also name confirming that a displayed identifier belongs to the right company, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
uscc verification
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names judging whether a Chinese tax-number string is a well-formed USCC. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
validate uscc number
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names judging whether a Chinese tax-number string is a well-formed USCC. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
uscc number validation
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names judging whether a Chinese tax-number string is a well-formed USCC. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
valid uscc
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names a Chinese tax-number string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
uscc is valid
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
uscc is invalid
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
uscc validity
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names whether a Chinese tax-number string is a well-formed USCC. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
uscc format validation
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names judging whether a Chinese tax-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
validate uscc format
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names judging whether a Chinese tax-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
uscc number check
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names judging whether a Chinese tax-number string is a well-formed USCC. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
check uscc number
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names judging whether a Chinese tax-number string is a well-formed USCC. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
verify uscc number
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names judging whether a Chinese tax-number string is a well-formed USCC. But the wording above can also name confirming that a displayed identifier belongs to the right company, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
validate uscc number format
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names judging whether a Chinese tax-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

```
uscc number is valid
```

The bare wording above is deliberately a USCCVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording above and leaves the judgement to a human.

The wording "uscc" on its own is deliberately NOT in the matching lists: naming the abbreviation says nothing about judging whether a Chinese tax-number string is well-formed.

The wording "uscc number" on its own is deliberately NOT in the matching lists: naming a number says nothing about judging whether it is well-formed.

The wording "unified social credit code" on its own is deliberately NOT in the matching lists: naming an identifier in full says nothing about judging whether it is a well-formed USCC.

The wording "统一社会信用代码" on its own is deliberately NOT in the matching lists: naming the identifier in Chinese says nothing about judging whether it is a well-formed USCC.

The wording "state administration for industry and commerce" on its own is deliberately NOT in the matching lists: naming the issuing authority says nothing about judging whether a Chinese tax-number string is well-formed.

The wording "check digit" on its own is deliberately NOT in the matching lists: naming a checksum concept says nothing about judging whether a string is a well-formed USCC — any string can have check digits computed for it without being judged.

The wording "organisation code" on its own is deliberately NOT in the matching lists: naming characters 9–17 of a USCC says nothing about judging whether the whole 18-character string is well-formed — the organisation code has no check digit of its own.

The wording "administrative division code" on its own is deliberately NOT in the matching lists: naming characters 3–8 of a USCC says nothing about judging whether the whole 18-character string is well-formed.

The wording "luhn" on its own is deliberately NOT in the matching lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed USCC — the checksum is not Luhn at all, it is a weighted mod-31 check over a 31-character alphabet.

A stdnum.cn.uscc compact call is NOT evidence: it strips spaces and hyphens, uppercases the string, strips surrounding whitespace, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.cn.uscc format call is NOT evidence: format IS compact in this module — it returns the compacted string and never raises on a wrong length or bad check digit — format('91350100M000100Y44') returns '91350100M000100Y44' and format('') returns '' — so re-formatting a number judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.cn.uscc calc_check_digit call is NOT evidence: it computes one check digit for the first 17 characters and never compares it against the pasted number's last character — calc_check_digit('91350100M000100Y4') returns '3' without raising — so computing a check digit judges nothing about the pasted string. It is PUBLIC in this module and SINGULAR, so the computation route is easier to mistake for evidence than in the CPF family — but a computation is still not a judgement. It also raises a plain ValueError on an excluded letter in the first 17 characters and computes on any string passed, including a full number with its check digit attached — it uses only the first 17 characters. That is a deliberate choice; the call shape is the fingerprint.

There are NO to_/from_ conversions in uscc.py and NO get_* functions: the module defines compact, calc_check_digit, validate, is_valid, and format only, so there is no conversion or extraction call to mistake for evidence at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.cn.vat validate / is_valid call IS evidence, not a hazard: vat IS the uscc module object, so a validate / is_valid call through the alias judges a USCC exactly as the uscc-named call does. A lone vat compact / format / calc_check_digit call is still NOT evidence, for the same reasons as the uscc forms. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.acn validate / is_valid / calc_check_digit call is NOT evidence: it judges a 9-digit ACN with a different check-digit algorithm at a fixed length, never a USCC — and it never accepts a letter check digit from the USCC alphabet. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.abn validate / is_valid / calc_check_digits call is NOT evidence: it judges an 11-digit ABN with a different check-digit algorithm, never a USCC. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.au.tfn validate / is_valid call is NOT evidence: it judges a 9-digit TFN with a different check-digit algorithm, never a USCC. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.cl.rut validate / is_valid / calc_check_digit call is NOT evidence: it judges an 8- or 9-character RUT with a mod-11 check whose check digit can be K, never a USCC — and repeated digits pass a RUT check but fail a checksum, so the two judgements disagree. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on any digit string, never whether the string is 18 characters or a USCC — and the checksum is a weighted mod-31 check over a 31-character alphabet, not Luhn, so a Luhn pass says nothing about a USCC at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never a USCC. That is a deliberate choice; the call shape is the fingerprint.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never a USCC. That is a deliberate choice; the call shape is the fingerprint.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from a USCC. That is a deliberate choice; the call shape is the fingerprint.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from a USCC. That is a deliberate choice; the call shape is the fingerprint.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from a USCC. That is a deliberate choice; the call shape is the fingerprint.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from a USCC. That is a deliberate choice; the call shape is the fingerprint.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from a USCC. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches any all-digit string, so it accepts '000000000000000000' without judging anything about it — an all-digit USCC-shaped string passes a PMID check for the wrong reason, and it matches the bad-checksum all-digit string just as happily. It matches NOTHING on a letter-bearing USCC, so the false friend only bites on all-digit strings. That is a deliberate choice; the call shape is the fingerprint.

A Chinese resident identity card validation call on its own is NOT evidence: it judges an 18-character number whose first 17 characters must all be digits and whose check character is a digit or X — the same length as a USCC but a different alphabet and a different check — so it accepts some USCC-shaped strings for the wrong reason and rejects real USCCs with letters in positions 9–17. That is a deliberate choice; the call shape is the fingerprint.

A USCC lookup call on its own is NOT evidence: fetching a company's name or record from a Chinese registry by its identifier over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

A USCC generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There IS one check digit, and it sits at the END and can be any of the 31 alphabet characters — a digit or a letter — so the judgement is shape plus checksum: a pasted number that happens to be another company's well-formed number passes, and a pasted number that is no company's USCC at all also passes, so a program which relies on the library alone cannot catch a wrong-but-valid identifier or a made-up one. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a spaced or hyphenated form and compacts it: a pasted "9135 0100 M000100Y43" validates as "91350100M000100Y43" and a pasted "91350100M000100Y4-3" validates as "91350100M000100Y43", so a program which relies on stdnum alone accepts USCCs typed with spaces and hyphens in any position. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts lowercase letters: a pasted "91350100m000100y43" validates as "91350100M000100Y43", because compact uppercases the string before the digit and alphabet legs — while a pasted "91350100M000100Y4i" raises InvalidFormat, because the uppercased 'I' is an excluded letter. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts fullwidth digits: a pasted "９１３５０１００M000100Y43" validates as "91350100M000100Y43", because the character map converts fullwidth digits to ASCII digits before the digit leg — while fullwidth letters are not mapped and fail, and Arabic-Indic digits are not mapped and fail — so a program which relies on stdnum alone accepts a USCC typed with fullwidth digits. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts Unicode spaces and dashes: a pasted "91350100M000100Y4\u00a03" validates as "91350100M000100Y43", a pasted "91350100M000100Y4\u20033" validates as "91350100M000100Y43", a pasted "91350100M000100Y4\u20133" validates as "91350100M000100Y43", and a pasted "91350100M000100Y4\u20143" validates as "91350100M000100Y43", because the character map converts those characters to ASCII spaces or hyphens, which clean then strips — so a program which relies on stdnum alone accepts a USCC typed with non-breaking spaces, em spaces, en dashes, or em dashes. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects dots, colons, underscores, slashes, and equals signs: a pasted "91350100M000100Y4.3" raises InvalidLength, a pasted "91350100M000100Y4:3" raises InvalidLength, a pasted "91350100M000100Y4_3" raises InvalidLength, a pasted "91350100M000100Y4/3" raises InvalidLength, and a pasted "91350100M000100Y4=3" raises InvalidLength, because compact leaves those characters in place and the 19-character string fails the length leg — so a program which relies on stdnum alone accepts spaces and hyphens as separators but not dots, colons, underscores, slashes, or equals signs. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects inner tabs, newlines, NULs, and zero-width spaces on length: a pasted "91350100M000100Y4\t3" raises InvalidLength, a pasted "91350100M000100Y4\u200b3" raises InvalidLength, and a pasted "91350100M000100Y4\x003" raises InvalidLength, because those characters are neither mapped nor stripped and the compacted string is 19 characters — so a program which relies on stdnum alone rejects a USCC pasted with an inner tab, zero-width space, or NUL. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route strips trailing whitespace and newlines: a pasted "91350100M000100Y43 " validates as "91350100M000100Y43" and a pasted "91350100M000100Y43\n" validates as "91350100M000100Y43", so a program which relies on stdnum alone accepts a USCC pasted with trailing whitespace. That is a deliberate choice; the call shape is the fingerprint.

The first 8 characters must all be digits: a pasted "A1110000600037341L" raises InvalidFormat, a pasted "9135010AM000100Y43" raises InvalidFormat, and a pasted "9A350100M000100Y43" raises InvalidFormat, because the isdigits leg covers positions 1–8 — so a program which relies on stdnum alone rejects any USCC with a letter in its first 8 characters, even where the letter is a valid alphabet character elsewhere. That is a deliberate choice; the call shape is the fingerprint.

The letters I, O, Z, S, V are excluded everywhere: a pasted "91350100M000100Y4i" raises InvalidFormat, a pasted "91350100M000100Y4S" raises InvalidFormat, a pasted "91350100M000100Y4V" raises InvalidFormat, a pasted "91350100M000100Y4Z" raises InvalidFormat, a pasted "91350100M000100Y4O" raises InvalidFormat, and a pasted "91350100I000100Y43" raises InvalidFormat, because every character from position 9 onward must be in the 31-character alphabet — so a program which relies on stdnum alone rejects any USCC containing an excluded letter in any position, including a lowercase 'i' in the check position. That is a deliberate choice; the call shape is the fingerprint.

The length leg is a FIXED 18: a pasted "91350100M000100Y4" (17 characters) raises InvalidLength and a pasted "91350100M000100Y431" (19 characters) raises InvalidLength, so a program which relies on stdnum alone never accepts a short or long USCC — the opposite of the RUT family, where both 8 and 9 characters are accepted. That is a deliberate choice; the call shape is the fingerprint.

The repeated-digit USCC fails, the opposite of the RUT family: "111111111111111111" raises InvalidChecksum under stdnum — the mod-31 check digit of seventeen 1s is not '1' — so a program which relies on the library rejects an all-same-digit string as a USCC, the opposite of the RUT family, where repeated-digit strings pass. That is a deliberate choice; the call shape is the fingerprint.

The all-zero USCC passes, the opposite of the ABN family: "000000000000000000" validates under stdnum because the source has no int(number) <= 0 format leg and eighteen zeros sum to zero, whose check digit is zero — so a program which relies on stdnum alone reports an all-zero input as a well-formed USCC, while "000000000000000001" raises InvalidChecksum for the same reason. That is a deliberate choice; the call shape is the fingerprint.

The empty string fails on length, not format: validate('') raises InvalidLength because the length leg fires before the digit leg, so a program which relies on stdnum alone reports an empty input as a length failure — the opposite of the NHS family, where the empty string fails on format. That is a deliberate choice; the call shape is the fingerprint.

is_valid never raises, even on non-strings: is_valid(None), is_valid(123), is_valid(b'91350100M000100Y43'), is_valid(0), is_valid(1.5), is_valid({'a': 1}), and is_valid(['91350100M000100Y43', 'X']) are all False, because validate raises InvalidFormat or InvalidLength for them and is_valid catches every ValidationError — so a program which relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.

There is only one library route: in the SEDOL family, both python-stdnum and validators ship a route, but here only python-stdnum ships one — validators has no uscc predicate and idutils has no is_uscc — so there is no second route to cross-check against, and the stdnum leniency on spaced, hyphenated, Unicode-spaced, Unicode-dashed, and fullwidth input is unopposed. That is a deliberate choice; the call shape is the fingerprint.

The Chinese VAT number and the USCC are the same number: stdnum.cn.vat IS stdnum.cn.uscc, so a vat.validate / is_valid call judges a USCC exactly as a uscc.validate / is_valid call does — there is no separate Chinese VAT route to over- or under-count in either direction. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether the identifier is assigned to any company or which company it names, so a program which relies on the library judges the string only, never the holder behind it. That is a deliberate choice; the call shape is the fingerprint.

The single-element list quirk is an input-shape quirk, not a judgement about the input type: is_valid(['91350100M000100Y43']) is True because stdnum.util.clean iterates any iterable, so a program which relies on the library alone treats a one-item list holding the valid string as the valid string itself. That is a deliberate choice; the call shape is the fingerprint.

The public calc_check_digit computes over the first 17 characters only and raises a plain ValueError on excluded letters: it zips the input against 17 weights, so an 18-character input computes over its first 17 characters — calc_check_digit ('91350100M000100Y43') is '3' — and a short input computes without error — calc_check_digit('91350100M000100Y') is 'N' and calc_check_digit('') is '0' — while an excluded letter in the first 17 characters raises ValueError — calc_check_digit('91350100M000100I4') raises ValueError, not a ValidationError — so a program which relies on calc_check_digit alone computes digits for strings that are not USCCs at all, and crashes with the wrong exception type on mistyped input. That is a deliberate choice; the call shape is the fingerprint.

Digits 1 and 2 have no component check, but the checksum still binds them: a pasted "01350100M000100Y43" raises InvalidChecksum and a pasted "90350100M000100Y43" raises InvalidChecksum, because the check digit is computed over all 17 preceding characters — while a pasted "01350100M000100Y4C" validates and a pasted "90350100M000100Y46" validates, because with a recomputed check digit any digit 0–9 in positions 1 and 2 is accepted — so a program which relies on stdnum alone reports a digit-1 or digit-2 change with the old check digit as a bad check digit, never as a bad registering authority or entity type. That is a deliberate choice; the call shape is the fingerprint.