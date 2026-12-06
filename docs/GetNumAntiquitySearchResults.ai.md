+++
title = "GetNumAntiquitySearchResults"
api_version = "101051"
category = "General"
+++

# GetNumAntiquitySearchResults

Returns the number of antiquity search results currently available.

## Signature

```lua
GetNumAntiquitySearchResults()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSearchResults | integer | The number of antiquity search results. |

## Example

```lua
local numResults = GetNumAntiquitySearchResults()
for resultIndex = 1, numResults do
    local result = GetAntiquitySearchResult(resultIndex)
end
