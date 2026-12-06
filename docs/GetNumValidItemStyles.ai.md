+++
title = "GetNumValidItemStyles"
api_version = "101051"
category = "General"
+++

# GetNumValidItemStyles

Returns the number of valid item styles available for the current crafting interaction.

## Signature

```lua
GetNumValidItemStyles()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numValidItemStyles | integer | The count of valid item styles. |

## Example

```lua
for itemStyleIndex = 1, GetNumValidItemStyles() do
    local validItemStyleId = GetValidItemStyleId(itemStyleIndex)
end
