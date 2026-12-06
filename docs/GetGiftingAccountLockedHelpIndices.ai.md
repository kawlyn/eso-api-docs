+++
title = "GetGiftingAccountLockedHelpIndices"
api_version = "101051"
category = "General"
+++

# GetGiftingAccountLockedHelpIndices

Retrieves the help category and index for the gifting account locked state.

## Signature

```lua
GetGiftingAccountLockedHelpIndices()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex:nilable | The help category index. |
| helpIndex | luaindex:nilable | The help index. |

## Example

```lua
local helpCategory, helpIndex = GetGiftingAccountLockedHelpIndices()
RequestShowSpecificHelp(helpCategory, helpIndex)
