+++
title = "GetSubclassingHelpIndices"
api_version = "101051"
category = "General"
+++

# GetSubclassingHelpIndices

Returns the help category and help indices for subclassing information.

## Signature

```lua
GetSubclassingHelpIndices()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex:nilable | The help category index for subclassing information. |
| helpIndex | luaindex:nilable | The help index for subclassing information. |

## Example

```lua
local helpCategoryIndex, helpIndex = GetSubclassingHelpIndices()
HELP:ShowSpecificHelp(helpCategoryIndex, helpIndex)
