+++
title = "GetAttributeUnspentPoints"
api_version = "101051"
category = "General"
+++

# GetAttributeUnspentPoints

Returns the number of attribute points the player has not yet spent.

## Signature

```lua
GetAttributeUnspentPoints()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| points | integer | The number of unspent attribute points. |

## Example

```lua
if GetAttributeUnspentPoints() > 0 then
    -- Player has points to spend
end
