+++
title = "GetActiveCompanionRapport"
api_version = "101051"
category = "General"
+++

# GetActiveCompanionRapport

Returns the rapport value for the currently active companion.

## Signature

```lua
GetActiveCompanionRapport()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rapport | integer | The rapport value for the currently active companion. |

## Example

```lua
local rapportValue = GetActiveCompanionRapport()
self.rapportBar:SetValue(rapportValue)
