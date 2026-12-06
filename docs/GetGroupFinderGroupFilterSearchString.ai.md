+++
title = "GetGroupFinderGroupFilterSearchString"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderGroupFilterSearchString

Returns the current search string used for filtering group finder groups.

## Signature

```lua
GetGroupFinderGroupFilterSearchString()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| searchString | string | The current search string used for filtering group finder groups. |

## Example

```lua
self.searchStringEditControl:SetText(GetGroupFinderGroupFilterSearchString())
