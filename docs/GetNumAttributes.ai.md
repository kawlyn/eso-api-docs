+++
title = "GetNumAttributes"
api_version = "101051"
category = "General"
+++

# GetNumAttributes

Returns the total number of attributes available in the game.

## Signature

```lua
GetNumAttributes()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAttributes | integer | The total number of attributes. |

## Example

```lua
local numAttributes = GetNumAttributes()
for i = 1, numAttributes do
    -- Process attribute i
end
