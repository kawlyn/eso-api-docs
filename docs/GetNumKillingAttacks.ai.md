+++
title = "GetNumKillingAttacks"
api_version = "101051"
category = "General"
+++

# GetNumKillingAttacks

Returns the number of killing attacks performed by the player.

## Signature

```lua
GetNumKillingAttacks()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numKillingAttacks | integer | The number of killing attacks. |

## Example

```lua
for i = 1, GetNumKillingAttacks() do
    -- Process attack i
end
