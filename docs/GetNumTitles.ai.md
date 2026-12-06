+++
title = "GetNumTitles"
api_version = "101051"
category = "General"
+++

# GetNumTitles

Returns the total number of titles available in the game.

## Signature

```lua
GetNumTitles()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| titleCount | integer | The total number of titles. |

## Example

```lua
local titleCount = GetNumTitles()
for i = 1, titleCount do
    local titleName = GetTitle(i)
    print("Title " .. i .. ": " .. titleName)
end
