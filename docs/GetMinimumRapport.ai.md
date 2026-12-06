+++
title = "GetMinimumRapport"
api_version = "101051"
category = "General"
+++

# GetMinimumRapport

Returns the minimum value for the companion's rapport bar.

## Signature

```lua
GetMinimumRapport()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| minRapport | integer | The minimum value for the companion's rapport bar. |

## Example

```lua
rapportBar:SetMinMax(GetMinimumRapport(), GetMaximumRapport())
