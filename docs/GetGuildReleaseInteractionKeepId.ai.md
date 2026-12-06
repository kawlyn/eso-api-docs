+++
title = "GetGuildReleaseInteractionKeepId"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetGuildReleaseInteractionKeepId

Returns the ID of the keep associated with the current guild release interaction.

## Signature

```lua
GetGuildReleaseInteractionKeepId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep associated with the guild release interaction. |

## Example

```lua
local keepId = GetGuildReleaseInteractionKeepId()
