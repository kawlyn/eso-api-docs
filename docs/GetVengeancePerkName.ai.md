+++
title = "GetVengeancePerkName"
api_version = "101051"
category = "General"
+++

# GetVengeancePerkName

Returns the display name of a vengeance perk based on its definition ID.

## Signature

```lua
GetVengeancePerkName(integer perkDefId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| perkDefId | integer | The definition ID of the vengeance perk. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| perkName | string | The display name of the vengeance perk. |

## Example

```lua
local perkId = 12345
local displayName = GetVengeancePerkName(perkId)
print(displayName)
