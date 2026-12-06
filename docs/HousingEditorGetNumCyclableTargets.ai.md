+++
title = "HousingEditorGetNumCyclableTargets"
api_version = "101051"
category = "General"
+++

# HousingEditorGetNumCyclableTargets

Returns the number of valid targets available for cycling in the housing editor.

## Signature

```lua
HousingEditorGetNumCyclableTargets()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTargets | integer | The number of valid targets available for cycling in the housing editor. |

## Example

```lua
if HousingEditorGetNumCyclableTargets() < 2 then
    -- The Cycle Target/Node button should only be visible when more than one valid target exists.
end
