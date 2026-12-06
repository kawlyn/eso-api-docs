+++
title = "GetAntiquitySearchResult"
api_version = "101051"
category = "General"
+++

# GetAntiquitySearchResult

Returns the antiquity ID for the specified search result index.

## Signature

```lua
GetAntiquitySearchResult(luaindex aIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| aIndex | luaindex | The index of the search result. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| aAntiquityId | integer | The antiquity ID associated with the result index. |

## Example

```lua
local numResults = GetNumAntiquitySearchResults()
for resultIndex = 1, numResults do
    local antiquityId = GetAntiquitySearchResult(resultIndex)
    print(antiquityId)
end
