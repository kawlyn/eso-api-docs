+++
title = "BCP47StringForZoOfficialLanguage"
api_version = "101051"
category = "General"
+++

# BCP47StringForZoOfficialLanguage

Returns a BCP 47 language tag string for the specified official language.

## Signature

```lua
BCP47StringForZoOfficialLanguage(OfficialLanguage language)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| language | OfficialLanguage | The official language identifier to convert. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| languageDescriptor | string | The BCP 47 language tag string corresponding to the input language. |

## Example

```lua
local tag = BCP47StringForZoOfficialLanguage(OFFICIAL_LANGUAGE_ENGLISH)
-- tag is "en"
