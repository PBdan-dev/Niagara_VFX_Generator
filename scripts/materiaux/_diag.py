def run():
    M=ref('/Game/VFXCreator/Templates/0_Materiaux/M_VFXM_MeshErosion')
    out={'props':call(O+'get_properties',{'instance':M,'properties':['blendMode','shadingModel']})}
    ex=call(MT+'get_expressions',{'material_or_function':M})
    for e in ex:
        e=e if isinstance(e,dict) else {'refPath':str(e)}
        if 'Custom' in e['refPath']:
            out['in']=call(MT+'get_expression_inputs',{'material_or_function':M,'expression':e})
    out['op']=call(MT+'get_property_input',{'material':M,'material_property':'MP_Opacity'})
    return out
