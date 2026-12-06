+++
title = "GetNumSmithingPatterns"
api_version = "101051"
category = "General"
+++

# GetNumSmithingPatterns

Returns the total number of smithing patterns available.

## Signature

```lua
GetNumSmithingPatterns()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| smithingPatterns | integer | The number of smithing patterns available. |

## Example

```lua
for nextPatternIndex = 1, GetNumSmithingPatterns() do
    -- Logic to handle pattern
end
