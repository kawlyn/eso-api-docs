+++
title = "GetVengeancePerkIconAtIndex"
api_version = "101051"
category = "General"
+++

# GetVengeancePerkIconAtIndex

Returns the texture name of the vengeance perk icon at the specified index.

## Signature

```lua
GetVengeancePerkIconAtIndex(luaindex perkIndex, luaindex:nilable roleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| perkIndex | luaindex | The index of the vengeance perk. |
| roleIndex | luaindex:nilable | The index of the role (optional). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture name of the perk icon. |

## Example

```lua
local icon = GetVengeancePerkIconAtIndex(1)
