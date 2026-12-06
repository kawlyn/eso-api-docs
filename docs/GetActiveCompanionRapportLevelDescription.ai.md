+++
title = "GetActiveCompanionRapportLevelDescription"
api_version = "101051"
category = "General"
+++

# GetActiveCompanionRapportLevelDescription

Returns the localized description string for a specific companion rapport level.

## Signature

```lua
GetActiveCompanionRapportLevelDescription(*[CompanionRapportLevel|#CompanionRapportLevel]* _rapportLevel_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rapportLevel | CompanionRapportLevel | The rapport level to get the description for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rapportLevelDescription | string | The localized description string for the rapport level. |

## Example

```lua
local rapportLevel = GetActiveCompanionRapportLevel()
local rapportDescription = GetActiveCompanionRapportLevelDescription(rapportLevel)
