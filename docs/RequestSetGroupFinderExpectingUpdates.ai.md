+++
title = "RequestSetGroupFinderExpectingUpdates"
api_version = "101051"
category = "Group & Instance"
+++

# RequestSetGroupFinderExpectingUpdates

Sets a flag indicating whether the group finder UI is currently visible and expecting updates.

## Signature

```lua
RequestSetGroupFinderExpectingUpdates(*bool* _isExpectingUpdates_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| isExpectingUpdates | bool | Indicates whether the group finder UI is currently visible and expecting updates. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function ZO_GroupFinder_SearchResultsList_Keyboard:OnStateChange(oldState, newState)
    if newState == SCENE_FRAGMENT_SHOWN then
        RequestSetGroupFinderExpectingUpdates(true)
        self:RefreshData()
    elseif newState == SCENE_FRAGMENT_HIDDEN then
        RequestSetGroupFinderExpectingUpdates(false)
    end
end
