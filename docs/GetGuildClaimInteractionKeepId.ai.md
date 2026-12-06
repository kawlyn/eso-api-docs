+++
title = "GetGuildClaimInteractionKeepId"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetGuildClaimInteractionKeepId

Returns the ID of the keep currently involved in a guild claim interaction.

## Signature

```lua
GetGuildClaimInteractionKeepId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep currently involved in a guild claim interaction. |

## Example

```lua
local keepId = GetGuildClaimInteractionKeepId()
local keepName = GetKeepName(keepId)
