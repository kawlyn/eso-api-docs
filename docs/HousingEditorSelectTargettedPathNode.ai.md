+++
title = "HousingEditorSelectTargettedPathNode"
api_version = "101051"
category = "General"
+++

# HousingEditorSelectTargettedPathNode

Selects the currently targeted path node in the housing editor and returns the result of the selection request.

## Signature

```lua
HousingEditorSelectTargettedPathNode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [HousingRequestResult|#HousingRequestResult] | The result of the path node selection request. |

## Example

```lua
local result = HousingEditorSelectTargettedPathNode()
