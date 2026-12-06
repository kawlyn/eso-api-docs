+++
title = "GetHelpIndicesFromHelpLink"
api_version = "101051"
category = "General"
+++

# GetHelpIndicesFromHelpLink

Parses a help link string to retrieve the associated help category index and help index.

## Signature

```lua
GetHelpIndicesFromHelpLink(string helpLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| helpLink | string | The help link string to parse. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex:nilable | The category index of the help link. |
| helpIndex | luaindex:nilable | The index of the help link. |

## Example

```lua
local helpCategoryIndex, helpIndex = GetHelpIndicesFromHelpLink(link)
