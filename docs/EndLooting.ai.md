+++
title = "EndLooting"
api_version = "101051"
category = "General"
+++

# EndLooting

Stops the current loot interaction and cleans up loot UI state.

## Signature

```lua
function EndLooting()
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
function OnStateChanged(oldState, newState)
    if newState == SCENE_HIDING then
        EndLooting()
        SCENE_MANAGER:RestoreHUDUIScene()
    end
end
