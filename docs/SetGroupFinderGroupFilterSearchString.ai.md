+++
title = "SetGroupFinderGroupFilterSearchString"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderGroupFilterSearchString

Sets the search string used to filter group finder listings.

## Signature

```lua
SetGroupFinderGroupFilterSearchString(string searchString)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| searchString | string | The text to use as the search filter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGroupFinderGroupFilterSearchString(control:GetText())
