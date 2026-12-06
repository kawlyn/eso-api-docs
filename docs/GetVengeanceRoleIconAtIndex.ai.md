+++
title = "GetVengeanceRoleIconAtIndex"
api_version = "101051"
category = "General"
+++

# GetVengeanceRoleIconAtIndex

Returns the texture name for the vengeance role icon at the specified index.

## Signature

```lua
GetVengeanceRoleIconAtIndex(*luaindex:nilable* _roleIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| roleIndex | luaindex:nilable | Index of the vengeance role loadout. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture name for the role icon. |

## Example

```lua
local icon = GetVengeanceRoleIconAtIndex(1)
