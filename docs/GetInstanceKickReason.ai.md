+++
title = "GetInstanceKickReason"
api_version = "101051"
category = "Group & Instance"
+++

# GetInstanceKickReason

Returns the reason for being kicked from the current instance.

## Signature

```lua
GetInstanceKickReason()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| reason | ForcedZoneExitCause | The reason for being kicked from the instance. |

## Example

```lua
local kickReason = GetInstanceKickReason()
if kickReason == INSTANCE_KICK_REASON_NOT_IN_REQUIRED_GROUP then
    -- Handle the specific kick reason
end
