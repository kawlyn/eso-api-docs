+++
title = "IsLooting"
api_version = "101051"
category = "General"
+++

# IsLooting

Checks if the player is currently looting an object.

## Signature

```lua
IsLooting()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isLooting | bool | Returns true if the player is looting, false otherwise. |

## Example

```lua
if not IsLooting() then
    ShowTradeWindow(self)
else
    self.waitingForLootWindow = true
end
