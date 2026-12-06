+++
title = "GetNumAchievementsSearchResults"
api_version = "101051"
category = "General"
+++

# GetNumAchievementsSearchResults

Returns the number of achievement search results currently available.

## Signature

```lua
GetNumAchievementsSearchResults()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSearchResults | integer | Returns the number of achievement search results. |

## Example

```lua
for i = 1, GetNumAchievementsSearchResults() do
    -- logic
end
