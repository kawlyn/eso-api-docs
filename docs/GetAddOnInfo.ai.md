+++
title = "GetAddOnInfo"
api_version = "101051"
category = "General"
+++

# GetAddOnInfo

Retrieves information about an add-on by its index.

## Signature

```lua
GetAddOnInfo(luaindex addOnIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| addOnIndex | luaindex | The index of the add-on. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the add-on. |
| title | string | The title of the add-on. |
| author | string | The author of the add-on. |
| description | string | The description of the add-on. |
| enabled | bool | Whether the add-on is enabled. |
| state | [AddOnLoadState|#AddOnLoadState] | The load state of the add-on. |
| isOutOfDate | bool | Whether the add-on is out of date. |
| isLibrary | bool | Whether the add-on is a library. |

## Example

```lua
local enabled, state = select(5, AddOnManager:GetAddOnInfo(index))
