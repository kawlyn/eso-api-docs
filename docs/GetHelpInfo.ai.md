+++
title = "GetHelpInfo"
api_version = "101051"
category = "General"
+++

# GetHelpInfo

Retrieves help information for a specific help category and index.

## Signature

```lua
GetHelpInfo(luaindex helpCategoryIndex, luaindex helpIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex | The index of the help category. |
| helpIndex | luaindex | The index of the help item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the help item. |
| description | string | The description text for the help item. |
| description2 | string | The second description text for the help item. |
| image | textureName:nilable | The texture name for the help item. |
| descriptionGamepad | string | The gamepad description text for the help item. |
| descriptionGamepad2 | string | The second gamepad description text for the help item. |
| showOptions | [HelpShowOptions|#HelpShowOptions] | The help show options for the help item. |

## Example

```lua
local helpName, _, _, _, _, _, showOption = GetHelpInfo(helpCategoryIndex, helpIndex)
