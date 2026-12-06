+++
title = "Clean"
api_version = "101051"
category = "General"
+++

# Clean

Removes or marks entries as deleted in a callback registry or resets dirty flags in guild history data.

## Signature

```lua
Clean()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
-- Example of cleaning a callback registry
local callbackObject = ZO_CallbackObject:New()
callbackObject:FireCallbacks("eventName", "arg")
callbackObject:Clean("eventName")

-- Example of cleaning guild history data
local guildHistoryData = ZO_GuildHistoryEventData_Base:New()
guildHistoryData:Dirty()
guildHistoryData:Clean()
