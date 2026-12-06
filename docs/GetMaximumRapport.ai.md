+++
title = "GetMaximumRapport"
api_version = "101051"
category = "General"
+++

# GetMaximumRapport

Returns the maximum value for the companion's rapport meter.

## Signature

```lua
GetMaximumRapport()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxRapport | integer | The maximum value for the companion's rapport meter. |

## Example

```lua
rapportBar:SetMinMax(GetMinimumRapport(), GetMaximumRapport())
