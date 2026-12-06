+++
title = "OnMapUpdateComplete"
api_version = "101051"
category = "General"
+++

# OnMapUpdateComplete

Called at the end of a map update cycle to disable logging enabled for a single update.

## Signature

```lua
OnMapUpdateComplete()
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
WORLD_MAP_MANAGER:Update(currentTimeS)

-- Call this at the end of the update to turn off any logging that was turned on for a single update.
OnMapUpdateComplete()
