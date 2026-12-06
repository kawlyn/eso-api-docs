+++
title = "GetKeepType"
api_version = "101051"
category = "General"
+++

# GetKeepType

Returns the type of a keep, either a Keep or a Resource Keep, based on the provided keep ID.

## Signature

```lua
GetKeepType(*integer* _keepId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keepType | KeepType | The type of the keep, which can be a Keep or a Resource Keep. |

## Example

```lua
local keepId, campaignId = GetGuildClaimedKeep(self.guildId)
local keepType = GetKeepType(keepId)
if keepType == KEEPTYPE_RESOURCE then
    -- Handle resource keep logic
end
