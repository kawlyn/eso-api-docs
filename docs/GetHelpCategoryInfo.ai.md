+++
title = "GetHelpCategoryInfo"
api_version = "101051"
category = "General"
+++

# GetHelpCategoryInfo

Retrieves the name, description, and icon paths for a specific help category index.

## Signature

```lua
GetHelpCategoryInfo(luaindex helpCategoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex | The index of the help category to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the help category. |
| description | string | The description of the help category. |
| upIcon | textureName | The texture path for the up icon. |
| downIcon | textureName | The texture path for the down icon. |
| overIcon | textureName | The texture path for the over icon. |
| gamepadIcon | textureName | The texture path for the gamepad icon. |
| gamepadName | string | The name of the help category for gamepad UI. |

## Example

```lua
local categoryName, _, upIcon, downIcon, overIcon = GetHelpCategoryInfo(1)
