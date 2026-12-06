+++
title = "RequestGroupFinderSearch"
api_version = "101051"
category = "Group & Instance"
+++

# RequestGroupFinderSearch

Initiates a search for a group finder match and returns a search ID.

## Signature

```lua
RequestGroupFinderSearch()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| searchId | integer:nilable | None |

## Example

```lua
local searchId = RequestGroupFinderSearch()
if searchId ~= nil then
    self.currentSearchId = searchId
    self:SetSearchState(ZO_GROUP_FINDER_SEARCH_STATES.WAITING)
end
