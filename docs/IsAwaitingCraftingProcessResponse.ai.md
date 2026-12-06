+++
title = "IsAwaitingCraftingProcessResponse"
api_version = "101051"
category = "General"
+++

# IsAwaitingCraftingProcessResponse

Checks if the game is waiting for a crafting process response.

## Signature

```lua
IsAwaitingCraftingProcessResponse()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCrafting | bool | Returns true if the game is waiting for a crafting process response. |

## Example

```lua
if IsAwaitingCraftingProcessResponse() then
    return
end
