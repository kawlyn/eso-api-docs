+++
title = "GetHelpId"
api_version = "101051"
category = "General"
+++

# GetHelpId

Returns the help ID for a specific help entry within a category.

## Signature

```lua
GetHelpId(*luaindex* _helpCategoryIndex_, *luaindex* _helpIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex | Index of the help category. |
| helpIndex | luaindex | Index of the help entry within the category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| helpId | integer:nilable | The help ID for the specified entry. |

## Example

```lua
local helpId = GetHelpId(1, 1)
d(helpId)
