+++
title = "GetNextActiveArtificialEffectId"
api_version = "101051"
category = "General"
+++

# GetNextActiveArtificialEffectId

Returns the next active artificial effect ID in the sequence, starting from the provided ID.

## Signature

```lua
GetNextActiveArtificialEffectId(*integer:nilable* _lastActiveEffectId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastActiveEffectId | integer:nilable | The ID of the last active artificial effect to find the next one after. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextActiveEffectId | integer:nilable | The ID of the next active artificial effect, or nil if there are no more. |

## Example

```lua
local lastId = nil
local nextId = GetNextActiveArtificialEffectId(lastId)
while nextId do
    -- Process the effect ID
    lastId = nextId
    nextId = GetNextActiveArtificialEffectId(nextId)
end
