+++
title = "ClearActivityFinderSearch"
api_version = "101051"
category = "General"
+++

# ClearActivityFinderSearch

Clears the current activity finder search.

## Signature

```lua
ClearActivityFinderSearch()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if IsCurrentlySearchingForGroup() then
    return
end

ClearActivityFinderSearch()

-- Add locations
for _, locationsByActivity in pairs(self.sortedLocationsData) do
    for _, location in ipairs(locationsByActivity) do
        -- Add location logic here
    end
end
