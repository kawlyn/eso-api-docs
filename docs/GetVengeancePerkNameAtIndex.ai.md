+++
title = "GetVengeancePerkNameAtIndex"
api_version = "101051"
category = "General"
+++

# GetVengeancePerkNameAtIndex

Returns the name of the vengeance perk at the specified index.

## Signature

```lua
GetVengeancePerkNameAtIndex(luaindex perkIndex, luaindex:nilable roleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| perkIndex | luaindex | The index of the vengeance perk. |
| roleIndex | luaindex:nilable | The index of the role (optional). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| perkName | string | The name of the vengeance perk. |

## Example

```lua
local perkName = GetVengeancePerkNameAtIndex(1)
