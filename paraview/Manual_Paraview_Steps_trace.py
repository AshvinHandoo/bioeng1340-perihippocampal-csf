# trace generated using paraview version 6.2.0-RC1
#import paraview
#paraview.compatibility.major = 6
#paraview.compatibility.minor = 2

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

# create a new 'Image Reader'
oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg = ImageReader(registrationName='OAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fseg.img', FileNames=['/Users/ashvinhandoo/Downloads/OAS1_0015_MR1/FSL_SEG/OAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fseg.img'])

# find source
oAS1_0010_MR1_mpr_n4_anon_111_t88_masked_gfc_fsegimg = FindSource('OAS1_0010_MR1_mpr_n4_anon_111_t88_masked_gfc_fseg.img')

# find source
oAS1_0010_MR1_mpr_n4_anon_111_t88_masked_gfcimg = FindSource('OAS1_0010_MR1_mpr_n4_anon_111_t88_masked_gfc.img')

# find source
calculator1 = FindSource('Calculator1')

# find source
contour1 = FindSource('Contour1')

# Properties modified on oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg
oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg.Set(
    DataScalarType='unsigned char',
    Dimensions=[176, 208, 176],
)

# get active view
renderView1 = GetActiveViewOrCreate('RenderView')

# show data in view
oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay = Show(oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg, renderView1, 'UniformGridRepresentation')

# trace defaults for the display properties.
oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay.Representation = 'Outline'

# reset view to fit data
renderView1.ResetCamera(False, 0.9)

# get the material library
materialLibrary1 = GetMaterialLibrary()

# find source
extractSubset1 = FindSource('ExtractSubset1')

# find source
contour2 = FindSource('Contour2')

# find source
descriptiveStatistics1 = FindSource('DescriptiveStatistics1')

# update the view to ensure updated data information
renderView1.Update()

# set scalar coloring
ColorBy(oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay, ('POINTS', 'ImageFile'))

# rescale color and/or opacity maps used to include current data range
oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay.RescaleTransferFunctionToDataRange(True, True)

# change representation type
oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay.SetRepresentationType('Slice')

# get color transfer function/color map for 'ImageFile'
imageFileLUT = GetColorTransferFunction('ImageFile')

# get opacity transfer function/opacity map for 'ImageFile'
imageFilePWF = GetOpacityTransferFunction('ImageFile')

# get 2D transfer function for 'ImageFile'
imageFileTF2D = GetTransferFunction2D('ImageFile')

# set active source
SetActiveSource(oAS1_0010_MR1_mpr_n4_anon_111_t88_masked_gfc_fsegimg)

# get display properties
oAS1_0010_MR1_mpr_n4_anon_111_t88_masked_gfc_fsegimgDisplay = GetRepresentation(oAS1_0010_MR1_mpr_n4_anon_111_t88_masked_gfc_fsegimg, view=renderView1)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=oAS1_0010_MR1_mpr_n4_anon_111_t88_masked_gfc_fsegimgDisplay)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=oAS1_0010_MR1_mpr_n4_anon_111_t88_masked_gfc_fsegimgDisplay.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=oAS1_0010_MR1_mpr_n4_anon_111_t88_masked_gfc_fsegimgDisplay)

# set active source
SetActiveSource(oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay)

# Properties modified on oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay
oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay.Slice = 99

# Properties modified on oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay
oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay.SliceMode = 'XZ Plane'

# create a new 'Calculator'
calculator2 = Calculator(registrationName='Calculator2', Input=oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg)

# Properties modified on calculator2
calculator2.Set(
    ResultArrayName='csf',
    Function='ImageFile == 1',
)

# show data in view
calculator2Display = Show(calculator2, renderView1, 'UniformGridRepresentation')

# trace defaults for the display properties.
calculator2Display.Representation = 'Outline'

# hide data in view
Hide(oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg, renderView1)

# show color bar/color legend
calculator2Display.SetScalarBarVisibility(renderView1, True)

# update the view to ensure updated data information
renderView1.Update()

# set active source
SetActiveSource(oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay)

# show data in view
oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay = Show(oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg, renderView1, 'UniformGridRepresentation')

# show color bar/color legend
oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay.SetScalarBarVisibility(renderView1, True)

# set active source
SetActiveSource(oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg)

# set active source
SetActiveSource(calculator2)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=calculator2Display.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=calculator2Display)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=calculator2Display.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=calculator2Display)

# create a new 'Extract Subset'
extractSubset2 = ExtractSubset(registrationName='ExtractSubset2', Input=calculator2)

# Properties modified on extractSubset2
extractSubset2.VOI = [48, 69, 92, 106, 50, 72]

# show data in view
extractSubset2Display = Show(extractSubset2, renderView1, 'UniformGridRepresentation')

# trace defaults for the display properties.
extractSubset2Display.Representation = 'Outline'

# show color bar/color legend
extractSubset2Display.SetScalarBarVisibility(renderView1, True)

# update the view to ensure updated data information
renderView1.Update()

# create a new 'Contour'
contour3 = Contour(registrationName='Contour3', Input=extractSubset2)

# hide data in view
Hide(oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg, renderView1)

# show data in view
contour3Display = Show(contour3, renderView1, 'GeometryRepresentation')

# trace defaults for the display properties.
contour3Display.Representation = 'Surface'

# show color bar/color legend
contour3Display.SetScalarBarVisibility(renderView1, True)

# update the view to ensure updated data information
renderView1.Update()

# get color transfer function/color map for 'csf'
csfLUT = GetColorTransferFunction('csf')

# get opacity transfer function/opacity map for 'csf'
csfPWF = GetOpacityTransferFunction('csf')

# get 2D transfer function for 'csf'
csfTF2D = GetTransferFunction2D('csf')

# turn off scalar coloring
ColorBy(contour3Display, None)

# Hide the scalar bar for this color map if no visible data is colored by it.
HideScalarBarIfNotNeeded(csfLUT, renderView1)

# change solid color
contour3Display.Set(
    AmbientColor=[1.0, 0.0, 0.0],
    DiffuseColor=[1.0, 0.0, 0.0],
)

renderView1.ResetActiveCameraToNegativeY()

# reset view to fit data
renderView1.ResetCamera(False, 0.9)

# set active source
SetActiveSource(extractSubset2)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=extractSubset2Display.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=extractSubset2Display)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=extractSubset2Display.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=extractSubset2Display)

# create a new 'Descriptive Statistics'
descriptiveStatistics2 = DescriptiveStatistics(registrationName='DescriptiveStatistics2', Input=extractSubset2,
    ModelInput=None)

# find view
spreadSheetView1 = FindViewOrCreate('SpreadSheetView1', viewtype='SpreadSheetView')

# set active view
SetActiveView(spreadSheetView1)

# set active view
SetActiveView(renderView1)

# set active view
SetActiveView(spreadSheetView1)

# show data in view
descriptiveStatistics2Display = Show(descriptiveStatistics2, spreadSheetView1, 'SpreadSheetRepresentation')

# show data in view
descriptiveStatistics1Display = Show(descriptiveStatistics1, spreadSheetView1, 'SpreadSheetRepresentation')

# show data in view
descriptiveStatistics2Display = Show(descriptiveStatistics2, spreadSheetView1, 'SpreadSheetRepresentation')

# set active view
SetActiveView(renderView1)

# set active view
SetActiveView(spreadSheetView1)

# show data in view
descriptiveStatistics1Display = Show(descriptiveStatistics1, spreadSheetView1, 'SpreadSheetRepresentation')

# show data in view
descriptiveStatistics2Display = Show(descriptiveStatistics2, spreadSheetView1, 'SpreadSheetRepresentation')

# Properties modified on descriptiveStatistics2
descriptiveStatistics2.VariablesofInterest = ['csf']

# show data in view
descriptiveStatistics2Display = Show(descriptiveStatistics2, spreadSheetView1, 'SpreadSheetRepresentation')

# update the view to ensure updated data information
spreadSheetView1.Update()

# show data in view
descriptiveStatistics1Display = Show(descriptiveStatistics1, spreadSheetView1, 'SpreadSheetRepresentation')

# show data in view
descriptiveStatistics2Display = Show(descriptiveStatistics2, spreadSheetView1, 'SpreadSheetRepresentation')

# show data in view
descriptiveStatistics1Display = Show(descriptiveStatistics1, spreadSheetView1, 'SpreadSheetRepresentation')

# set active source
SetActiveSource(descriptiveStatistics1)

# set active view
SetActiveView(renderView1)

# get display properties
descriptiveStatistics1Display_1 = GetRepresentation(descriptiveStatistics1, view=renderView1)

# set active source
SetActiveSource(oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay)

# show data in view
oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay = Show(oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg, renderView1, 'UniformGridRepresentation')

# show color bar/color legend
oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimgDisplay.SetScalarBarVisibility(renderView1, True)

# hide data in view
Hide(oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg, renderView1)

# set active source
SetActiveSource(oAS1_0015_MR1_mpr_n3_anon_111_t88_masked_gfc_fsegimg)

# set active source
SetActiveSource(calculator2)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=calculator2Display.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=calculator2Display)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=calculator2Display.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=calculator2Display)

# create a new 'Extract Subset'
extractSubset3 = ExtractSubset(registrationName='ExtractSubset3', Input=calculator2)

# Properties modified on extractSubset3
extractSubset3.VOI = [106, 127, 92, 106, 50, 72]

# show data in view
extractSubset3Display = Show(extractSubset3, renderView1, 'UniformGridRepresentation')

# trace defaults for the display properties.
extractSubset3Display.Representation = 'Outline'

# show color bar/color legend
extractSubset3Display.SetScalarBarVisibility(renderView1, True)

# update the view to ensure updated data information
renderView1.Update()

# create a new 'Contour'
contour4 = Contour(registrationName='Contour4', Input=extractSubset3)

# show data in view
contour4Display = Show(contour4, renderView1, 'GeometryRepresentation')

# trace defaults for the display properties.
contour4Display.Representation = 'Surface'

# show color bar/color legend
contour4Display.SetScalarBarVisibility(renderView1, True)

# update the view to ensure updated data information
renderView1.Update()

# turn off scalar coloring
ColorBy(contour4Display, None)

# Hide the scalar bar for this color map if no visible data is colored by it.
HideScalarBarIfNotNeeded(csfLUT, renderView1)

# change solid color
contour4Display.Set(
    AmbientColor=[1.0, 0.0, 0.0],
    DiffuseColor=[1.0, 0.0, 0.0],
)

# set active source
SetActiveSource(extractSubset3)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=extractSubset3Display.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=extractSubset3Display)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=extractSubset3Display.SliceFunction)

# toggle interactive widget visibility (only when running from the GUI)
HideInteractiveWidgets(proxy=extractSubset3Display)

# create a new 'Descriptive Statistics'
descriptiveStatistics3 = DescriptiveStatistics(registrationName='DescriptiveStatistics3', Input=extractSubset3,
    ModelInput=None)

# set active view
SetActiveView(spreadSheetView1)

# show data in view
descriptiveStatistics3Display = Show(descriptiveStatistics3, spreadSheetView1, 'SpreadSheetRepresentation')

# Properties modified on descriptiveStatistics3
descriptiveStatistics3.VariablesofInterest = ['csf']

# show data in view
descriptiveStatistics3Display = Show(descriptiveStatistics3, spreadSheetView1, 'SpreadSheetRepresentation')

# update the view to ensure updated data information
spreadSheetView1.Update()

#================================================================
# addendum: following script captures some of the application
# state to faithfully reproduce the visualization during playback
#================================================================

# get layout
layout2 = GetLayout()

# get layout
layout1 = GetLayoutByName("Layout #1")

#--------------------------------
# saving layout sizes for layouts

# layout/tab size in pixels
layout2.SetSize(400, 400)

# layout/tab size in pixels
layout1.SetSize(1188, 1346)

#-----------------------------------
# saving camera placements for views

# current camera placement for renderView1
renderView1.Set(
    CameraPosition=[87.5, 726.7998933235209, 87.5],
    CameraFocalPoint=[87.5, 103.5, 87.5],
    CameraViewUp=[0.0, 0.0, 1.0],
    CameraParallelScale=161.32188320249674,
)


##--------------------------------------------
## You may need to add some code at the end of this python script depending on your usage, eg:
#
## Render all views to see them appears
# RenderAllViews()
#
## Interact with the view, usefull when running from pvpython
# Interact()
#
## Save a screenshot of the active view
# SaveScreenshot("path/to/screenshot.png")
#
## Save a screenshot of a layout (multiple splitted view)
# SaveScreenshot("path/to/screenshot.png", GetLayout())
#
## Save all "Extractors" from the pipeline browser
# SaveExtracts()
#
## Save a animation of the current active view
# SaveAnimation()
#
## Please refer to the documentation of paraview.simple
## https://www.paraview.org/paraview-docs/nightly/python/
##--------------------------------------------