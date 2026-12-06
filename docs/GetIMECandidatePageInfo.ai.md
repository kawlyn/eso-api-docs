+++
title = "GetIMECandidatePageInfo"
api_version = "101051"
category = "General"
+++

# GetIMECandidatePageInfo

Retrieves the index of the currently selected candidate, the starting index of the current page, and the number of candidates displayed on the current page.

## Signature

```lua
GetIMECandidatePageInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| selectedIndex | luaindex | The index of the currently selected candidate. |
| pageStartIndex | luaindex | The starting index of the current page of candidates. |
| pageSize | integer | The number of candidates displayed on the current page. |

## Example

```lua
local selectedIndex, pageStartIndex, pageSize = windowManager:GetIMECandidatePageInfo()
