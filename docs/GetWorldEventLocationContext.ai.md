+++
title = "GetWorldEventLocationContext"
api_version = "101051"
category = "General"
+++

# GetWorldEventLocationContext

Retrieves the context of a world event location based on the provided instance ID.

## Signature

```lua
GetWorldEventLocationContext(*integer* _worldEventInstanceId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldEventInstanceId | integer | The unique identifier of the world event instance. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| locationContext | WorldEventLocationContext | The context of the world event location. |

## Example

```lua
local context = GetWorldEventLocationContext(worldEventInstanceId)
if context == WORLD_EVENT_LOCATION_CONTEXT_UNIT then
    -- Logic to handle unit context
end
