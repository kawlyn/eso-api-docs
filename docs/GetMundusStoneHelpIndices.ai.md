+++
title = "GetMundusStoneHelpIndices"
api_version = "101051"
category = "General"
+++

# GetMundusStoneHelpIndices

Retrieves the help category and help indices for the Mundus Stone to display specific help information.

## Signature

```lua
GetMundusStoneHelpIndices()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex:nilable | The help category index for the Mundus Stone. |
| helpIndex | luaindex:nilable | The help index for the Mundus Stone. |

## Example

```lua
local helpCategoryIndex, helpIndex = GetMundusStoneHelpIndices()
HELP:ShowSpecificHelp(helpCategoryIndex, helpIndex)
