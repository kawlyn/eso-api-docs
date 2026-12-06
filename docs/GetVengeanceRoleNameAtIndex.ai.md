+++
title = "GetVengeanceRoleNameAtIndex"
api_version = "101051"
category = "General"
+++

# GetVengeanceRoleNameAtIndex

Returns the name of the vengeance role at the specified index.

## Signature

```lua
GetVengeanceRoleNameAtIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the vengeance role. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| roleName | string | The name of the vengeance role at the specified index. |

## Example

```lua
local roleName = GetVengeanceRoleNameAtIndex(1)
