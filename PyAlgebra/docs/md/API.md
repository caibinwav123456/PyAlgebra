# Table of Contents

* [algebra](#algebra)
  * [AlgebraError](#algebra.AlgebraError)
  * [AlgebraVerifyFail](#algebra.AlgebraVerifyFail)
  * [DebugLevel](#algebra.DebugLevel)
  * [SetDebugLevel](#algebra.SetDebugLevel)
  * [Ring](#algebra.Ring)
  * [TypeFactory](#algebra.TypeFactory)
  * [TypeGraph](#algebra.TypeGraph)
  * [verify](#algebra.verify)
  * [\*](#algebra.*)
  * [AlgebraicWrapper](#algebra.AlgebraicWrapper)
  * [WrapperEx](#algebra.WrapperEx)
  * [RingUtils](#algebra.RingUtils)
  * [MCD](#algebra.MCD)
  * [NilType](#algebra.NilType)
  * [IntType](#algebra.IntType)
  * [RatType](#algebra.RatType)
  * [RatCplxType](#algebra.RatCplxType)
  * [PolyType](#algebra.PolyType)
  * [PolyFracType](#algebra.PolyFracType)
  * [PolyEngine](#algebra.PolyEngine)
  * [PolyMath](#algebra.PolyMath)
  * [Reduction](#algebra.Reduction)
  * [\_\_all\_\_](#algebra.__all__)
* [AlgebraError](#algebra.AlgebraError)
  * [Enum](#algebra.AlgebraError.Enum)
  * [auto](#algebra.AlgebraError.auto)
  * [\_ALGEBRA\_BOOT\_LOAD\_COUNTER](#algebra.AlgebraError._ALGEBRA_BOOT_LOAD_COUNTER)
  * [AlgebraError](#algebra.AlgebraError.AlgebraError)
    * [\_\_new\_\_](#algebra.AlgebraError.AlgebraError.__new__)
    * [code](#algebra.AlgebraError.AlgebraError.code)
    * [msg](#algebra.AlgebraError.AlgebraError.msg)
    * [FromCode](#algebra.AlgebraError.AlgebraError.FromCode)
    * [\_\_repr\_\_](#algebra.AlgebraError.AlgebraError.__repr__)
    * [\_\_str\_\_](#algebra.AlgebraError.AlgebraError.__str__)
    * [NO\_ERROR](#algebra.AlgebraError.AlgebraError.NO_ERROR)
    * [FALLBACK\_FLAG\_NOT\_ALIGNED](#algebra.AlgebraError.AlgebraError.FALLBACK_FLAG_NOT_ALIGNED)
    * [NORMALIZE\_FLAG\_NOT\_ALIGNED](#algebra.AlgebraError.AlgebraError.NORMALIZE_FLAG_NOT_ALIGNED)
    * [DOMAIN\_NOT\_ALIGNED](#algebra.AlgebraError.AlgebraError.DOMAIN_NOT_ALIGNED)
    * [DOMAIN\_CONFLICT](#algebra.AlgebraError.AlgebraError.DOMAIN_CONFLICT)
    * [TRAIT\_NOT\_ALIGNED](#algebra.AlgebraError.AlgebraError.TRAIT_NOT_ALIGNED)
    * [DIVIDE\_BY\_ZERO](#algebra.AlgebraError.AlgebraError.DIVIDE_BY_ZERO)
    * [BAD\_DEMOTION](#algebra.AlgebraError.AlgebraError.BAD_DEMOTION)
    * [BAD\_PROMOTION](#algebra.AlgebraError.AlgebraError.BAD_PROMOTION)
    * [BAD\_REDUCTION](#algebra.AlgebraError.AlgebraError.BAD_REDUCTION)
    * [RING\_COMPUTE\_CHECK\_FAILED](#algebra.AlgebraError.AlgebraError.RING_COMPUTE_CHECK_FAILED)
    * [RING\_COMPUTE\_FAILED](#algebra.AlgebraError.AlgebraError.RING_COMPUTE_FAILED)
    * [PARAM\_CONSISTENCY\_CHECK\_FAILED](#algebra.AlgebraError.AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED)
    * [TREE\_CONSISTENCY\_CHECK\_FAILED](#algebra.AlgebraError.AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
    * [TYPE\_GRAPH\_INIT\_FAILED](#algebra.AlgebraError.AlgebraError.TYPE_GRAPH_INIT_FAILED)
    * [TYPE\_GRAPH\_REG\_FAILED](#algebra.AlgebraError.AlgebraError.TYPE_GRAPH_REG_FAILED)
    * [TYPE\_GRAPH\_ROUTE\_FAILED](#algebra.AlgebraError.AlgebraError.TYPE_GRAPH_ROUTE_FAILED)
    * [BUILD\_VMAP\_FAILED](#algebra.AlgebraError.AlgebraError.BUILD_VMAP_FAILED)
    * [VAR\_MAP\_NOT\_SORTED](#algebra.AlgebraError.AlgebraError.VAR_MAP_NOT_SORTED)
* [AlgebraicWrapper](#algebra.AlgebraicWrapper)
  * [annotations](#algebra.AlgebraicWrapper.annotations)
  * [abstractmethod](#algebra.AlgebraicWrapper.abstractmethod)
  * [RingType](#algebra.AlgebraicWrapper.RingType)
  * [\*](#algebra.AlgebraicWrapper.*)
  * [WrapperFlags](#algebra.AlgebraicWrapper.WrapperFlags)
  * [special\_cache](#algebra.AlgebraicWrapper.special_cache)
  * [AlgebraicWrapper](#algebra.AlgebraicWrapper.AlgebraicWrapper)
    * [\_\_init\_\_](#algebra.AlgebraicWrapper.AlgebraicWrapper.__init__)
    * [normalize](#algebra.AlgebraicWrapper.AlgebraicWrapper.normalize)
    * [promote](#algebra.AlgebraicWrapper.AlgebraicWrapper.promote)
    * [fallback](#algebra.AlgebraicWrapper.AlgebraicWrapper.fallback)
    * [\_dispatch\_promotion\_](#algebra.AlgebraicWrapper.AlgebraicWrapper._dispatch_promotion_)
    * [\_dispatch\_fallback\_](#algebra.AlgebraicWrapper.AlgebraicWrapper._dispatch_fallback_)
* [BaseList](#algebra.BaseList)
  * [annotations](#algebra.BaseList.annotations)
  * [get\_trait\_with\_domain](#algebra.BaseList.get_trait_with_domain)
  * [BaseList](#algebra.BaseList.BaseList)
    * [\_\_init\_\_](#algebra.BaseList.BaseList.__init__)
    * [\_\_repr\_\_](#algebra.BaseList.BaseList.__repr__)
    * [tail](#algebra.BaseList.BaseList.tail)
    * [get\_copy](#algebra.BaseList.BaseList.get_copy)
    * [\_\_eq\_\_](#algebra.BaseList.BaseList.__eq__)
    * [equal\_list](#algebra.BaseList.BaseList.equal_list)
    * [zip](#algebra.BaseList.BaseList.zip)
    * [hinge](#algebra.BaseList.BaseList.hinge)
* [CommStruct](#algebra.CommStruct)
  * [OrderedDict](#algebra.CommStruct.OrderedDict)
  * [TypeVar](#algebra.CommStruct.TypeVar)
  * [Generic](#algebra.CommStruct.Generic)
  * [Optional](#algebra.CommStruct.Optional)
  * [Any](#algebra.CommStruct.Any)
  * [K](#algebra.CommStruct.K)
  * [V](#algebra.CommStruct.V)
  * [IdentityLRUCache](#algebra.CommStruct.IdentityLRUCache)
    * [\_\_init\_\_](#algebra.CommStruct.IdentityLRUCache.__init__)
    * [get](#algebra.CommStruct.IdentityLRUCache.get)
    * [put](#algebra.CommStruct.IdentityLRUCache.put)
    * [clear](#algebra.CommStruct.IdentityLRUCache.clear)
    * [\_\_len\_\_](#algebra.CommStruct.IdentityLRUCache.__len__)
    * [\_\_contains\_\_](#algebra.CommStruct.IdentityLRUCache.__contains__)
* [DomainLevel](#algebra.DomainLevel)
  * [IntEnum](#algebra.DomainLevel.IntEnum)
  * [auto](#algebra.DomainLevel.auto)
  * [\*](#algebra.DomainLevel.*)
  * [DomainLevel](#algebra.DomainLevel.DomainLevel)
    * [NIL](#algebra.DomainLevel.DomainLevel.NIL)
    * [INT](#algebra.DomainLevel.DomainLevel.INT)
    * [RAT](#algebra.DomainLevel.DomainLevel.RAT)
    * [CPLX](#algebra.DomainLevel.DomainLevel.CPLX)
    * [POLY](#algebra.DomainLevel.DomainLevel.POLY)
    * [FRAC](#algebra.DomainLevel.DomainLevel.FRAC)
  * [MAX\_DOMAIN\_LEVEL](#algebra.DomainLevel.MAX_DOMAIN_LEVEL)
  * [MIN\_DOMAIN\_LEVEL](#algebra.DomainLevel.MIN_DOMAIN_LEVEL)
  * [trait\_dict](#algebra.DomainLevel.trait_dict)
  * [div\_struct\_array](#algebra.DomainLevel.div_struct_array)
  * [euclidean\_offset\_list](#algebra.DomainLevel.euclidean_offset_list)
  * [division\_offset\_list](#algebra.DomainLevel.division_offset_list)
  * [composite\_offset\_list](#algebra.DomainLevel.composite_offset_list)
  * [trait\_list](#algebra.DomainLevel.trait_list)
  * [div\_struct\_map](#algebra.DomainLevel.div_struct_map)
  * [get\_trait\_with\_domain](#algebra.DomainLevel.get_trait_with_domain)
  * [aquire\_trait](#algebra.DomainLevel.aquire_trait)
  * [get\_domain\_with\_trait](#algebra.DomainLevel.get_domain_with_trait)
  * [has\_div\_element](#algebra.DomainLevel.has_div_element)
  * [setup\_trait\_list](#algebra.DomainLevel.setup_trait_list)
  * [setup\_trait\_map](#algebra.DomainLevel.setup_trait_map)
  * [setup\_div\_struct\_map](#algebra.DomainLevel.setup_div_struct_map)
* [FlagsEnum](#algebra.FlagsEnum)
  * [IntEnum](#algebra.FlagsEnum.IntEnum)
  * [auto](#algebra.FlagsEnum.auto)
  * [FlagsEnum](#algebra.FlagsEnum.FlagsEnum)
* [GaussianInt](#algebra.GaussianInt)
  * [annotations](#algebra.GaussianInt.annotations)
  * [AlgebraError](#algebra.GaussianInt.AlgebraError)
  * [verify](#algebra.GaussianInt.verify)
  * [ReductionIntf](#algebra.GaussianInt.ReductionIntf)
  * [GaussianInt](#algebra.GaussianInt.GaussianInt)
    * [\_\_init\_\_](#algebra.GaussianInt.GaussianInt.__init__)
    * [\_\_repr\_\_](#algebra.GaussianInt.GaussianInt.__repr__)
    * [\_\_add\_\_](#algebra.GaussianInt.GaussianInt.__add__)
    * [\_\_sub\_\_](#algebra.GaussianInt.GaussianInt.__sub__)
    * [\_\_mul\_\_](#algebra.GaussianInt.GaussianInt.__mul__)
    * [\_\_neg\_\_](#algebra.GaussianInt.GaussianInt.__neg__)
    * [\_\_eq\_\_](#algebra.GaussianInt.GaussianInt.__eq__)
    * [is\_unit](#algebra.GaussianInt.GaussianInt.is_unit)
    * [\_get\_div\_struct\_](#algebra.GaussianInt.GaussianInt._get_div_struct_)
    * [\_get\_num\_den\_](#algebra.GaussianInt.GaussianInt._get_num_den_)
    * [\_idivmod\_nearest\_](#algebra.GaussianInt.GaussianInt._idivmod_nearest_)
    * [\_\_divmod\_\_](#algebra.GaussianInt.GaussianInt.__divmod__)
    * [\_\_floordiv\_\_](#algebra.GaussianInt.GaussianInt.__floordiv__)
    * [\_\_mod\_\_](#algebra.GaussianInt.GaussianInt.__mod__)
    * [\_\_bool\_\_](#algebra.GaussianInt.GaussianInt.__bool__)
* [IntType](#algebra.IntType)
  * [annotations](#algebra.IntType.annotations)
  * [AlgebraError](#algebra.IntType.AlgebraError)
  * [verify](#algebra.IntType.verify)
  * [div\_struct](#algebra.IntType.div_struct)
  * [div\_num\_den](#algebra.IntType.div_num_den)
  * [AlgebraicWrapper](#algebra.IntType.AlgebraicWrapper)
  * [EuclideanWrapper](#algebra.IntType.EuclideanWrapper)
  * [DomainLevel](#algebra.IntType.DomainLevel)
  * [WrapperFlags](#algebra.IntType.WrapperFlags)
  * [TypeFactory](#algebra.IntType.TypeFactory)
  * [TypeGraph](#algebra.IntType.TypeGraph)
  * [IntType](#algebra.IntType.IntType)
    * [\_\_init\_\_](#algebra.IntType.IntType.__init__)
    * [\_\_repr\_\_](#algebra.IntType.IntType.__repr__)
    * [\_\_add\_\_](#algebra.IntType.IntType.__add__)
    * [\_\_sub\_\_](#algebra.IntType.IntType.__sub__)
    * [\_\_mul\_\_](#algebra.IntType.IntType.__mul__)
    * [\_\_neg\_\_](#algebra.IntType.IntType.__neg__)
    * [\_\_eq\_\_](#algebra.IntType.IntType.__eq__)
    * [\_\_divmod\_\_](#algebra.IntType.IntType.__divmod__)
    * [\_\_bool\_\_](#algebra.IntType.IntType.__bool__)
    * [is\_one](#algebra.IntType.IntType.is_one)
    * [is\_unit](#algebra.IntType.IntType.is_unit)
    * [\_get\_div\_struct\_](#algebra.IntType.IntType._get_div_struct_)
    * [\_get\_num\_den\_](#algebra.IntType.IntType._get_num_den_)
    * [normalize](#algebra.IntType.IntType.normalize)
    * [promote](#algebra.IntType.IntType.promote)
    * [fallback](#algebra.IntType.IntType.fallback)
* [MCD](#algebra.MCD)
  * [mcd](#algebra.MCD.mcd)
  * [lcm](#algebra.MCD.lcm)
* [NilType](#algebra.NilType)
  * [annotations](#algebra.NilType.annotations)
  * [AlgebraError](#algebra.NilType.AlgebraError)
  * [verify](#algebra.NilType.verify)
  * [AlgebraicWrapper](#algebra.NilType.AlgebraicWrapper)
  * [DomainLevel](#algebra.NilType.DomainLevel)
  * [TypeFactory](#algebra.NilType.TypeFactory)
  * [NilType](#algebra.NilType.NilType)
    * [\_instance](#algebra.NilType.NilType._instance)
    * [\_initialized](#algebra.NilType.NilType._initialized)
    * [\_\_init\_\_](#algebra.NilType.NilType.__init__)
    * [\_\_new\_\_](#algebra.NilType.NilType.__new__)
    * [\_\_repr\_\_](#algebra.NilType.NilType.__repr__)
    * [\_\_add\_\_](#algebra.NilType.NilType.__add__)
    * [\_\_sub\_\_](#algebra.NilType.NilType.__sub__)
    * [\_\_mul\_\_](#algebra.NilType.NilType.__mul__)
    * [\_\_neg\_\_](#algebra.NilType.NilType.__neg__)
    * [\_\_eq\_\_](#algebra.NilType.NilType.__eq__)
    * [\_\_bool\_\_](#algebra.NilType.NilType.__bool__)
    * [normalize](#algebra.NilType.NilType.normalize)
    * [promote](#algebra.NilType.NilType.promote)
    * [fallback](#algebra.NilType.NilType.fallback)
* [PolyEngine](#algebra.PolyEngine)
  * [annotations](#algebra.PolyEngine.annotations)
  * [AlgebraError](#algebra.PolyEngine.AlgebraError)
  * [verify](#algebra.PolyEngine.verify)
  * [DebugLevel](#algebra.PolyEngine.DebugLevel)
  * [RuntimeConfig](#algebra.PolyEngine.RuntimeConfig)
  * [BaseList](#algebra.PolyEngine.BaseList)
  * [Ring](#algebra.PolyEngine.Ring)
  * [DomainLevel](#algebra.PolyEngine.DomainLevel)
  * [TraitFlags](#algebra.PolyEngine.TraitFlags)
  * [CalcFullBaseChain](#algebra.PolyEngine.CalcFullBaseChain)
  * [\_push\_in\_stack\_](#algebra.PolyEngine._push_in_stack_)
  * [\_pop\_back\_stack\_](#algebra.PolyEngine._pop_back_stack_)
  * [\_sub\_verify\_tree\_](#algebra.PolyEngine._sub_verify_tree_)
  * [VerifyAlgebraTree](#algebra.PolyEngine.VerifyAlgebraTree)
  * [CalcFullBaseChainOnRing](#algebra.PolyEngine.CalcFullBaseChainOnRing)
  * [VerifyAlgebraTreeOnRing](#algebra.PolyEngine.VerifyAlgebraTreeOnRing)
* [PolyFracType](#algebra.PolyFracType)
  * [annotations](#algebra.PolyFracType.annotations)
  * [AlgebraError](#algebra.PolyFracType.AlgebraError)
  * [verify](#algebra.PolyFracType.verify)
  * [RuntimeConfig](#algebra.PolyFracType.RuntimeConfig)
  * [DebugLevel](#algebra.PolyFracType.DebugLevel)
  * [AlgebraicWrapper](#algebra.PolyFracType.AlgebraicWrapper)
  * [DivisionCompWrapper](#algebra.PolyFracType.DivisionCompWrapper)
  * [div\_struct](#algebra.PolyFracType.div_struct)
  * [div\_num\_den](#algebra.PolyFracType.div_num_den)
  * [DomainLevel](#algebra.PolyFracType.DomainLevel)
  * [WrapperFlags](#algebra.PolyFracType.WrapperFlags)
  * [TraitFlags](#algebra.PolyFracType.TraitFlags)
  * [BaseList](#algebra.PolyFracType.BaseList)
  * [\*](#algebra.PolyFracType.*)
  * [\*](#algebra.PolyFracType.*)
  * [\*](#algebra.PolyFracType.*)
  * [TypeFactory](#algebra.PolyFracType.TypeFactory)
  * [TypeGraph](#algebra.PolyFracType.TypeGraph)
  * [PolyFracInitStructure](#algebra.PolyFracType.PolyFracInitStructure)
    * [\_\_init\_\_](#algebra.PolyFracType.PolyFracInitStructure.__init__)
  * [PolyFracType](#algebra.PolyFracType.PolyFracType)
    * [\_\_init\_\_](#algebra.PolyFracType.PolyFracType.__init__)
    * [\_\_repr\_\_](#algebra.PolyFracType.PolyFracType.__repr__)
    * [\_\_iter\_\_](#algebra.PolyFracType.PolyFracType.__iter__)
    * [\_\_add\_\_](#algebra.PolyFracType.PolyFracType.__add__)
    * [\_\_sub\_\_](#algebra.PolyFracType.PolyFracType.__sub__)
    * [\_\_mul\_\_](#algebra.PolyFracType.PolyFracType.__mul__)
    * [\_\_neg\_\_](#algebra.PolyFracType.PolyFracType.__neg__)
    * [\_\_eq\_\_](#algebra.PolyFracType.PolyFracType.__eq__)
    * [\_\_truediv\_\_](#algebra.PolyFracType.PolyFracType.__truediv__)
    * [\_\_bool\_\_](#algebra.PolyFracType.PolyFracType.__bool__)
    * [is\_one](#algebra.PolyFracType.PolyFracType.is_one)
    * [is\_unit](#algebra.PolyFracType.PolyFracType.is_unit)
    * [\_get\_div\_struct\_](#algebra.PolyFracType.PolyFracType._get_div_struct_)
    * [\_get\_num\_den\_](#algebra.PolyFracType.PolyFracType._get_num_den_)
    * [fake\_create\_var\_map](#algebra.PolyFracType.PolyFracType.fake_create_var_map)
    * [final\_adjust\_den](#algebra.PolyFracType.PolyFracType.final_adjust_den)
    * [normalize](#algebra.PolyFracType.PolyFracType.normalize)
    * [promote](#algebra.PolyFracType.PolyFracType.promote)
    * [fallback](#algebra.PolyFracType.PolyFracType.fallback)
* [PolyMath](#algebra.PolyMath)
  * [annotations](#algebra.PolyMath.annotations)
  * [List](#algebra.PolyMath.List)
  * [Tuple](#algebra.PolyMath.Tuple)
  * [AlgebraError](#algebra.PolyMath.AlgebraError)
  * [verify](#algebra.PolyMath.verify)
  * [DomainLevel](#algebra.PolyMath.DomainLevel)
  * [TraitFlags](#algebra.PolyMath.TraitFlags)
  * [VarMgr](#algebra.PolyMath.VarMgr)
    * [UnionMap](#algebra.PolyMath.VarMgr.UnionMap)
    * [IntersectMap](#algebra.PolyMath.VarMgr.IntersectMap)
    * [BuildTransientMap](#algebra.PolyMath.VarMgr.BuildTransientMap)
    * [BuildVarMap](#algebra.PolyMath.VarMgr.BuildVarMap)
    * [ReduceVarMap](#algebra.PolyMath.VarMgr.ReduceVarMap)
  * [PolyMath](#algebra.PolyMath.PolyMath)
    * [MAX\_FLAT\_MUL\_ITER\_ITEM\_CNT](#algebra.PolyMath.PolyMath.MAX_FLAT_MUL_ITER_ITEM_CNT)
    * [SetMulWindowSize](#algebra.PolyMath.PolyMath.SetMulWindowSize)
    * [IterExpandMul](#algebra.PolyMath.PolyMath.IterExpandMul)
    * [\_gen\_remapped\_pow\_tuple\_](#algebra.PolyMath.PolyMath._gen_remapped_pow_tuple_)
    * [\_mul\_combine\_pow\_tuple\_](#algebra.PolyMath.PolyMath._mul_combine_pow_tuple_)
    * [\_remapped\_pred\_key\_](#algebra.PolyMath.PolyMath._remapped_pred_key_)
    * [SortPolynomialTerms](#algebra.PolyMath.PolyMath.SortPolynomialTerms)
    * [NilTermContainer](#algebra.PolyMath.PolyMath.NilTermContainer)
    * [IterList](#algebra.PolyMath.PolyMath.IterList)
    * [MergeTerms](#algebra.PolyMath.PolyMath.MergeTerms)
    * [CombineTerms](#algebra.PolyMath.PolyMath.CombineTerms)
    * [PreStream](#algebra.PolyMath.PolyMath.PreStream)
    * [MergingAddition](#algebra.PolyMath.PolyMath.MergingAddition)
    * [MergingSubtraction](#algebra.PolyMath.PolyMath.MergingSubtraction)
    * [StreamingMultiplication](#algebra.PolyMath.PolyMath.StreamingMultiplication)
    * [StreamingDivision](#algebra.PolyMath.PolyMath.StreamingDivision)
* [PolyType](#algebra.PolyType)
  * [annotations](#algebra.PolyType.annotations)
  * [AlgebraError](#algebra.PolyType.AlgebraError)
  * [verify](#algebra.PolyType.verify)
  * [DebugLevel](#algebra.PolyType.DebugLevel)
  * [RuntimeConfig](#algebra.PolyType.RuntimeConfig)
  * [AlgebraicWrapper](#algebra.PolyType.AlgebraicWrapper)
  * [EuclideanCompWrapper](#algebra.PolyType.EuclideanCompWrapper)
  * [div\_struct](#algebra.PolyType.div_struct)
  * [div\_num\_den](#algebra.PolyType.div_num_den)
  * [DomainLevel](#algebra.PolyType.DomainLevel)
  * [aquire\_trait](#algebra.PolyType.aquire_trait)
  * [WrapperFlags](#algebra.PolyType.WrapperFlags)
  * [TraitFlags](#algebra.PolyType.TraitFlags)
  * [BaseList](#algebra.PolyType.BaseList)
  * [\*](#algebra.PolyType.*)
  * [\*](#algebra.PolyType.*)
  * [\*](#algebra.PolyType.*)
  * [TypeFactory](#algebra.PolyType.TypeFactory)
  * [TypeGraph](#algebra.PolyType.TypeGraph)
  * [PolyType](#algebra.PolyType.PolyType)
    * [\_\_init\_\_](#algebra.PolyType.PolyType.__init__)
    * [\_\_repr\_\_](#algebra.PolyType.PolyType.__repr__)
    * [\_\_iter\_\_](#algebra.PolyType.PolyType.__iter__)
    * [\_gen\_zero\_node\_](#algebra.PolyType.PolyType._gen_zero_node_)
    * [\_gen\_one\_node\_](#algebra.PolyType.PolyType._gen_one_node_)
    * [\_\_add\_\_](#algebra.PolyType.PolyType.__add__)
    * [\_\_sub\_\_](#algebra.PolyType.PolyType.__sub__)
    * [\_\_mul\_\_](#algebra.PolyType.PolyType.__mul__)
    * [\_\_neg\_\_](#algebra.PolyType.PolyType.__neg__)
    * [\_\_eq\_\_](#algebra.PolyType.PolyType.__eq__)
    * [\_\_divmod\_\_](#algebra.PolyType.PolyType.__divmod__)
    * [\_\_bool\_\_](#algebra.PolyType.PolyType.__bool__)
    * [is\_one](#algebra.PolyType.PolyType.is_one)
    * [is\_unit](#algebra.PolyType.PolyType.is_unit)
    * [\_get\_div\_struct\_](#algebra.PolyType.PolyType._get_div_struct_)
    * [\_get\_num\_den\_](#algebra.PolyType.PolyType._get_num_den_)
    * [sort\_and\_combine\_terms](#algebra.PolyType.PolyType.sort_and_combine_terms)
    * [align\_var\_map](#algebra.PolyType.PolyType.align_var_map)
    * [normalize](#algebra.PolyType.PolyType.normalize)
    * [promote](#algebra.PolyType.PolyType.promote)
    * [fallback](#algebra.PolyType.PolyType.fallback)
* [RatCplxType](#algebra.RatCplxType)
  * [annotations](#algebra.RatCplxType.annotations)
  * [AlgebraError](#algebra.RatCplxType.AlgebraError)
  * [verify](#algebra.RatCplxType.verify)
  * [AlgebraicWrapper](#algebra.RatCplxType.AlgebraicWrapper)
  * [DivisionWrapper](#algebra.RatCplxType.DivisionWrapper)
  * [DomainLevel](#algebra.RatCplxType.DomainLevel)
  * [WrapperFlags](#algebra.RatCplxType.WrapperFlags)
  * [div\_struct](#algebra.RatCplxType.div_struct)
  * [div\_num\_den](#algebra.RatCplxType.div_num_den)
  * [DivisionRing](#algebra.RatCplxType.DivisionRing)
  * [GaussianInt](#algebra.RatCplxType.GaussianInt)
  * [lcm](#algebra.RatCplxType.lcm)
  * [TypeFactory](#algebra.RatCplxType.TypeFactory)
  * [TypeGraph](#algebra.RatCplxType.TypeGraph)
  * [RatCplxType](#algebra.RatCplxType.RatCplxType)
    * [\_\_init\_\_](#algebra.RatCplxType.RatCplxType.__init__)
    * [\_\_repr\_\_](#algebra.RatCplxType.RatCplxType.__repr__)
    * [\_\_add\_\_](#algebra.RatCplxType.RatCplxType.__add__)
    * [\_\_sub\_\_](#algebra.RatCplxType.RatCplxType.__sub__)
    * [\_\_mul\_\_](#algebra.RatCplxType.RatCplxType.__mul__)
    * [\_\_neg\_\_](#algebra.RatCplxType.RatCplxType.__neg__)
    * [\_\_eq\_\_](#algebra.RatCplxType.RatCplxType.__eq__)
    * [\_\_truediv\_\_](#algebra.RatCplxType.RatCplxType.__truediv__)
    * [\_\_bool\_\_](#algebra.RatCplxType.RatCplxType.__bool__)
    * [is\_one](#algebra.RatCplxType.RatCplxType.is_one)
    * [is\_unit](#algebra.RatCplxType.RatCplxType.is_unit)
    * [\_get\_div\_struct\_](#algebra.RatCplxType.RatCplxType._get_div_struct_)
    * [\_get\_num\_den\_](#algebra.RatCplxType.RatCplxType._get_num_den_)
    * [normalize](#algebra.RatCplxType.RatCplxType.normalize)
    * [promote](#algebra.RatCplxType.RatCplxType.promote)
    * [fallback](#algebra.RatCplxType.RatCplxType.fallback)
* [RatType](#algebra.RatType)
  * [annotations](#algebra.RatType.annotations)
  * [AlgebraError](#algebra.RatType.AlgebraError)
  * [verify](#algebra.RatType.verify)
  * [div\_struct](#algebra.RatType.div_struct)
  * [div\_num\_den](#algebra.RatType.div_num_den)
  * [AlgebraicWrapper](#algebra.RatType.AlgebraicWrapper)
  * [DivisionWrapper](#algebra.RatType.DivisionWrapper)
  * [DomainLevel](#algebra.RatType.DomainLevel)
  * [WrapperFlags](#algebra.RatType.WrapperFlags)
  * [mcd](#algebra.RatType.mcd)
  * [lcm](#algebra.RatType.lcm)
  * [TypeFactory](#algebra.RatType.TypeFactory)
  * [TypeGraph](#algebra.RatType.TypeGraph)
  * [RatType](#algebra.RatType.RatType)
    * [\_\_init\_\_](#algebra.RatType.RatType.__init__)
    * [\_\_repr\_\_](#algebra.RatType.RatType.__repr__)
    * [\_\_add\_\_](#algebra.RatType.RatType.__add__)
    * [\_\_sub\_\_](#algebra.RatType.RatType.__sub__)
    * [\_\_mul\_\_](#algebra.RatType.RatType.__mul__)
    * [\_\_neg\_\_](#algebra.RatType.RatType.__neg__)
    * [\_\_eq\_\_](#algebra.RatType.RatType.__eq__)
    * [\_\_truediv\_\_](#algebra.RatType.RatType.__truediv__)
    * [\_\_bool\_\_](#algebra.RatType.RatType.__bool__)
    * [is\_one](#algebra.RatType.RatType.is_one)
    * [is\_unit](#algebra.RatType.RatType.is_unit)
    * [\_get\_div\_struct\_](#algebra.RatType.RatType._get_div_struct_)
    * [\_get\_num\_den\_](#algebra.RatType.RatType._get_num_den_)
    * [normalize](#algebra.RatType.RatType.normalize)
    * [promote](#algebra.RatType.RatType.promote)
    * [fallback](#algebra.RatType.RatType.fallback)
* [Reduction](#algebra.Reduction)
  * [annotations](#algebra.Reduction.annotations)
  * [Tuple](#algebra.Reduction.Tuple)
  * [Callable](#algebra.Reduction.Callable)
  * [AlgebraError](#algebra.Reduction.AlgebraError)
  * [verify](#algebra.Reduction.verify)
  * [DebugLevel](#algebra.Reduction.DebugLevel)
  * [RuntimeConfig](#algebra.Reduction.RuntimeConfig)
  * [PolyMath](#algebra.Reduction.PolyMath)
  * [VarMgr](#algebra.Reduction.VarMgr)
  * [Ring](#algebra.Reduction.Ring)
  * [AlgebraicWrapper](#algebra.Reduction.AlgebraicWrapper)
  * [\*](#algebra.Reduction.*)
  * [TraitFlags](#algebra.Reduction.TraitFlags)
  * [WrapperFlags](#algebra.Reduction.WrapperFlags)
  * [mcd](#algebra.Reduction.mcd)
  * [TypeFactory](#algebra.Reduction.TypeFactory)
  * [wrap\_up\_with\_container](#algebra.Reduction.wrap_up_with_container)
  * [BaseList](#algebra.Reduction.BaseList)
  * [IntEnum](#algebra.Reduction.IntEnum)
  * [auto](#algebra.Reduction.auto)
  * [FlagsEnum](#algebra.Reduction.FlagsEnum)
  * [ReductionTarget](#algebra.Reduction.ReductionTarget)
    * [ZERO\_REMAINDER](#algebra.Reduction.ReductionTarget.ZERO_REMAINDER)
    * [UNIT\_REMAINDER](#algebra.Reduction.ReductionTarget.UNIT_REMAINDER)
  * [ReductionType](#algebra.Reduction.ReductionType)
    * [CALC\_MCD](#algebra.Reduction.ReductionType.CALC_MCD)
    * [CALC\_LCM](#algebra.Reduction.ReductionType.CALC_LCM)
    * [CALC\_L\_REM](#algebra.Reduction.ReductionType.CALC_L_REM)
    * [CALC\_R\_REM](#algebra.Reduction.ReductionType.CALC_R_REM)
    * [CALC\_BEZUR\_COEFF](#algebra.Reduction.ReductionType.CALC_BEZUR_COEFF)
  * [reduce\_result](#algebra.Reduction.reduce_result)
    * [\_\_init\_\_](#algebra.Reduction.reduce_result.__init__)
  * [Reduction](#algebra.Reduction.Reduction)
    * [Reductor](#algebra.Reduction.Reduction.Reductor)
    * [IntReductor](#algebra.Reduction.Reduction.IntReductor)
    * [\_handle\_mcd\_result\_](#algebra.Reduction.Reduction._handle_mcd_result_)
    * [\_handle\_zero\_mcd\_result\_](#algebra.Reduction.Reduction._handle_zero_mcd_result_)
    * [\_handle\_post\_reduction\_](#algebra.Reduction.Reduction._handle_post_reduction_)
    * [ExecutePolyReduction](#algebra.Reduction.Reduction.ExecutePolyReduction)
    * [ExecuteIntReduction](#algebra.Reduction.Reduction.ExecuteIntReduction)
    * [\_extract\_coeff\_factors\_](#algebra.Reduction.Reduction._extract_coeff_factors_)
    * [\_reduce\_poly\_coeffs\_](#algebra.Reduction.Reduction._reduce_poly_coeffs_)
    * [PolyReduceSingleVar](#algebra.Reduction.Reduction.PolyReduceSingleVar)
    * [PolyReduceSingleVarBaseInt](#algebra.Reduction.Reduction.PolyReduceSingleVarBaseInt)
    * [PolyDemoteNonMainVars](#algebra.Reduction.Reduction.PolyDemoteNonMainVars)
    * [PolyLiftLowerVars](#algebra.Reduction.Reduction.PolyLiftLowerVars)
    * [PolyReduceMultiVar](#algebra.Reduction.Reduction.PolyReduceMultiVar)
* [Ring](#algebra.Ring)
  * [annotations](#algebra.Ring.annotations)
  * [\*](#algebra.Ring.*)
  * [\*](#algebra.Ring.*)
  * [RingType](#algebra.Ring.RingType)
  * [AlgebraicWrapper](#algebra.Ring.AlgebraicWrapper)
  * [WrapperFlags](#algebra.Ring.WrapperFlags)
  * [\*](#algebra.Ring.*)
  * [NilType](#algebra.Ring.NilType)
  * [special\_cache](#algebra.Ring.special_cache)
  * [SpecialCacheStatus](#algebra.Ring.SpecialCacheStatus)
  * [IdentityLRUCache](#algebra.Ring.IdentityLRUCache)
  * [FlagsEnum](#algebra.Ring.FlagsEnum)
  * [RingCheckFlags](#algebra.Ring.RingCheckFlags)
    * [PROMOTE\_WITH\_TRAIT](#algebra.Ring.RingCheckFlags.PROMOTE_WITH_TRAIT)
    * [STRICT\_ALIGNMENT](#algebra.Ring.RingCheckFlags.STRICT_ALIGNMENT)
  * [Ring](#algebra.Ring.Ring)
    * [\_TOP\_LEVEL\_PROMOTE\_CACHE](#algebra.Ring.Ring._TOP_LEVEL_PROMOTE_CACHE)
    * [\_CANONICAL\_INT\_ONE](#algebra.Ring.Ring._CANONICAL_INT_ONE)
    * [\_get\_canonical\_int\_one\_](#algebra.Ring.Ring._get_canonical_int_one_)
    * [\_\_init\_\_](#algebra.Ring.Ring.__init__)
    * [\_\_repr\_\_](#algebra.Ring.Ring.__repr__)
    * [\_\_add\_\_](#algebra.Ring.Ring.__add__)
    * [\_\_sub\_\_](#algebra.Ring.Ring.__sub__)
    * [\_\_mul\_\_](#algebra.Ring.Ring.__mul__)
    * [\_\_neg\_\_](#algebra.Ring.Ring.__neg__)
    * [\_\_eq\_\_](#algebra.Ring.Ring.__eq__)
    * [\_\_bool\_\_](#algebra.Ring.Ring.__bool__)
    * [\_get\_div\_struct\_](#algebra.Ring.Ring._get_div_struct_)
    * [\_get\_num\_den\_](#algebra.Ring.Ring._get_num_den_)
    * [is\_unit](#algebra.Ring.Ring.is_unit)
    * [zero](#algebra.Ring.Ring.zero)
    * [one](#algebra.Ring.Ring.one)
    * [is\_one](#algebra.Ring.Ring.is_one)
    * [\_gen\_ring\_](#algebra.Ring.Ring._gen_ring_)
    * [\_init\_cache\_](#algebra.Ring.Ring._init_cache_)
    * [\_init\_promote\_cache\_](#algebra.Ring.Ring._init_promote_cache_)
    * [\_fill\_cache\_with\_full\_chain\_](#algebra.Ring.Ring._fill_cache_with_full_chain_)
    * [\_init\_comcache\_for\_unary\_op\_](#algebra.Ring.Ring._init_comcache_for_unary_op_)
    * [\_pre\_check\_promote\_](#algebra.Ring.Ring._pre_check_promote_)
    * [\_specified\_check\_](#algebra.Ring.Ring._specified_check_)
    * [promote\_to\_top\_level](#algebra.Ring.Ring.promote_to_top_level)
    * [\_check\_and\_promote\_](#algebra.Ring.Ring._check_and_promote_)
    * [\_transfer\_domain\_level\_](#algebra.Ring.Ring._transfer_domain_level_)
    * [\_get\_real\_level\_](#algebra.Ring.Ring._get_real_level_)
    * [\_can\_transfer\_to\_level\_](#algebra.Ring.Ring._can_transfer_to_level_)
* [RingEx](#algebra.RingEx)
  * [annotations](#algebra.RingEx.annotations)
  * [AlgebraError](#algebra.RingEx.AlgebraError)
  * [verify](#algebra.RingEx.verify)
  * [RuntimeConfig](#algebra.RingEx.RuntimeConfig)
  * [DebugLevel](#algebra.RingEx.DebugLevel)
  * [EuclideanTrait](#algebra.RingEx.EuclideanTrait)
  * [DivisionTrait](#algebra.RingEx.DivisionTrait)
  * [Ring](#algebra.RingEx.Ring)
  * [RingCheckFlags](#algebra.RingEx.RingCheckFlags)
  * [DomainLevel](#algebra.RingEx.DomainLevel)
  * [get\_trait\_with\_domain](#algebra.RingEx.get_trait_with_domain)
  * [AlgebraicWrapper](#algebra.RingEx.AlgebraicWrapper)
  * [TraitFlags](#algebra.RingEx.TraitFlags)
  * [NilType](#algebra.RingEx.NilType)
  * [special\_cache](#algebra.RingEx.special_cache)
  * [SpecialCacheStatus](#algebra.RingEx.SpecialCacheStatus)
  * [BaseList](#algebra.RingEx.BaseList)
  * [copy](#algebra.RingEx.copy)
  * [EuclideanRing](#algebra.RingEx.EuclideanRing)
    * [\_\_init\_\_](#algebra.RingEx.EuclideanRing.__init__)
    * [\_\_divmod\_\_](#algebra.RingEx.EuclideanRing.__divmod__)
    * [\_specified\_check\_](#algebra.RingEx.EuclideanRing._specified_check_)
    * [\_gen\_ring\_](#algebra.RingEx.EuclideanRing._gen_ring_)
  * [DivisionRing](#algebra.RingEx.DivisionRing)
    * [\_\_init\_\_](#algebra.RingEx.DivisionRing.__init__)
    * [\_\_truediv\_\_](#algebra.RingEx.DivisionRing.__truediv__)
    * [\_specified\_check\_](#algebra.RingEx.DivisionRing._specified_check_)
    * [\_gen\_ring\_](#algebra.RingEx.DivisionRing._gen_ring_)
  * [CompRing](#algebra.RingEx.CompRing)
    * [\_\_init\_\_](#algebra.RingEx.CompRing.__init__)
    * [\_\_repr\_\_](#algebra.RingEx.CompRing.__repr__)
    * [\_\_iter\_\_](#algebra.RingEx.CompRing.__iter__)
    * [\_specified\_check\_](#algebra.RingEx.CompRing._specified_check_)
    * [\_gen\_ring\_](#algebra.RingEx.CompRing._gen_ring_)
    * [\_init\_cache\_](#algebra.RingEx.CompRing._init_cache_)
    * [\_init\_promote\_cache\_](#algebra.RingEx.CompRing._init_promote_cache_)
    * [\_fill\_cache\_with\_full\_chain\_](#algebra.RingEx.CompRing._fill_cache_with_full_chain_)
    * [\_init\_comcache\_for\_unary\_op\_](#algebra.RingEx.CompRing._init_comcache_for_unary_op_)
    * [\_pre\_check\_promote\_](#algebra.RingEx.CompRing._pre_check_promote_)
    * [\_transfer\_domain\_level\_](#algebra.RingEx.CompRing._transfer_domain_level_)
    * [\_can\_transfer\_to\_level\_](#algebra.RingEx.CompRing._can_transfer_to_level_)
  * [EuclideanCompRing](#algebra.RingEx.EuclideanCompRing)
    * [\_\_init\_\_](#algebra.RingEx.EuclideanCompRing.__init__)
    * [\_specified\_check\_](#algebra.RingEx.EuclideanCompRing._specified_check_)
    * [\_gen\_ring\_](#algebra.RingEx.EuclideanCompRing._gen_ring_)
  * [DivisionCompRing](#algebra.RingEx.DivisionCompRing)
    * [\_\_init\_\_](#algebra.RingEx.DivisionCompRing.__init__)
    * [\_specified\_check\_](#algebra.RingEx.DivisionCompRing._specified_check_)
    * [\_gen\_ring\_](#algebra.RingEx.DivisionCompRing._gen_ring_)
* [RingType](#algebra.RingType)
  * [annotations](#algebra.RingType.annotations)
  * [ABC](#algebra.RingType.ABC)
  * [abstractmethod](#algebra.RingType.abstractmethod)
  * [div\_struct](#algebra.RingType.div_struct)
    * [\_\_init\_\_](#algebra.RingType.div_struct.__init__)
  * [div\_num\_den](#algebra.RingType.div_num_den)
    * [\_\_init\_\_](#algebra.RingType.div_num_den.__init__)
  * [CriticalElementIntf](#algebra.RingType.CriticalElementIntf)
    * [zero](#algebra.RingType.CriticalElementIntf.zero)
    * [one](#algebra.RingType.CriticalElementIntf.one)
    * [is\_one](#algebra.RingType.CriticalElementIntf.is_one)
  * [ReductionIntf](#algebra.RingType.ReductionIntf)
    * [is\_unit](#algebra.RingType.ReductionIntf.is_unit)
    * [\_get\_div\_struct\_](#algebra.RingType.ReductionIntf._get_div_struct_)
    * [\_get\_num\_den\_](#algebra.RingType.ReductionIntf._get_num_den_)
  * [RingType](#algebra.RingType.RingType)
    * [\_\_init\_\_](#algebra.RingType.RingType.__init__)
    * [\_\_add\_\_](#algebra.RingType.RingType.__add__)
    * [\_\_sub\_\_](#algebra.RingType.RingType.__sub__)
    * [\_\_mul\_\_](#algebra.RingType.RingType.__mul__)
    * [\_\_neg\_\_](#algebra.RingType.RingType.__neg__)
    * [\_\_eq\_\_](#algebra.RingType.RingType.__eq__)
    * [\_\_bool\_\_](#algebra.RingType.RingType.__bool__)
    * [zero](#algebra.RingType.RingType.zero)
    * [one](#algebra.RingType.RingType.one)
    * [is\_one](#algebra.RingType.RingType.is_one)
    * [is\_unit](#algebra.RingType.RingType.is_unit)
    * [\_get\_div\_struct\_](#algebra.RingType.RingType._get_div_struct_)
    * [\_get\_num\_den\_](#algebra.RingType.RingType._get_num_den_)
  * [DivisionTrait](#algebra.RingType.DivisionTrait)
    * [\_\_truediv\_\_](#algebra.RingType.DivisionTrait.__truediv__)
  * [EuclideanTrait](#algebra.RingType.EuclideanTrait)
    * [\_\_divmod\_\_](#algebra.RingType.EuclideanTrait.__divmod__)
    * [\_\_floordiv\_\_](#algebra.RingType.EuclideanTrait.__floordiv__)
    * [\_\_mod\_\_](#algebra.RingType.EuclideanTrait.__mod__)
* [RingUtils](#algebra.RingUtils)
  * [annotations](#algebra.RingUtils.annotations)
  * [\_wrap\_up\_with\_container\_](#algebra.RingUtils._wrap_up_with_container_)
  * [wrap\_up\_with\_container](#algebra.RingUtils.wrap_up_with_container)
* [SpecialCache](#algebra.SpecialCache)
  * [annotations](#algebra.SpecialCache.annotations)
  * [BaseList](#algebra.SpecialCache.BaseList)
  * [FlagsEnum](#algebra.SpecialCache.FlagsEnum)
  * [auto](#algebra.SpecialCache.auto)
  * [SpecialCacheStatus](#algebra.SpecialCache.SpecialCacheStatus)
    * [ALGEBRA\_OBJ\_NOT\_STRICTLY\_ALIGNED](#algebra.SpecialCache.SpecialCacheStatus.ALGEBRA_OBJ_NOT_STRICTLY_ALIGNED)
  * [special\_cache](#algebra.SpecialCache.special_cache)
    * [\_\_init\_\_](#algebra.SpecialCache.special_cache.__init__)
    * [\_\_bool\_\_](#algebra.SpecialCache.special_cache.__bool__)
    * [link](#algebra.SpecialCache.special_cache.link)
* [TraitFlags](#algebra.TraitFlags)
  * [auto](#algebra.TraitFlags.auto)
  * [FlagsEnum](#algebra.TraitFlags.FlagsEnum)
  * [TraitFlags](#algebra.TraitFlags.TraitFlags)
    * [EUCLIDEAN](#algebra.TraitFlags.TraitFlags.EUCLIDEAN)
    * [DIVISION](#algebra.TraitFlags.TraitFlags.DIVISION)
    * [COMPOSITE](#algebra.TraitFlags.TraitFlags.COMPOSITE)
* [TypeFactory](#algebra.TypeFactory)
  * [annotations](#algebra.TypeFactory.annotations)
  * [TYPE\_CHECKING](#algebra.TypeFactory.TYPE_CHECKING)
  * [importlib](#algebra.TypeFactory.importlib)
  * [DomainLevel](#algebra.TypeFactory.DomainLevel)
  * [MAX\_DOMAIN\_LEVEL](#algebra.TypeFactory.MAX_DOMAIN_LEVEL)
  * [TypeFactory](#algebra.TypeFactory.TypeFactory)
    * [register](#algebra.TypeFactory.TypeFactory.register)
    * [create](#algebra.TypeFactory.TypeFactory.create)
* [TypeGraph](#algebra.TypeGraph)
  * [Callable](#algebra.TypeGraph.Callable)
  * [Optional](#algebra.TypeGraph.Optional)
  * [List](#algebra.TypeGraph.List)
  * [Tuple](#algebra.TypeGraph.Tuple)
  * [AlgebraError](#algebra.TypeGraph.AlgebraError)
  * [verify](#algebra.TypeGraph.verify)
  * [WarningLevel](#algebra.TypeGraph.WarningLevel)
  * [TRACE\_LOG](#algebra.TypeGraph.TRACE_LOG)
  * [DebugLevel](#algebra.TypeGraph.DebugLevel)
  * [RuntimeConfig](#algebra.TypeGraph.RuntimeConfig)
  * [DomainLevel](#algebra.TypeGraph.DomainLevel)
  * [MAX\_DOMAIN\_LEVEL](#algebra.TypeGraph.MAX_DOMAIN_LEVEL)
  * [AlgebraicWrapper](#algebra.TypeGraph.AlgebraicWrapper)
  * [WrapperFlags](#algebra.TypeGraph.WrapperFlags)
  * [wrap\_up\_with\_container](#algebra.TypeGraph.wrap_up_with_container)
  * [special\_cache](#algebra.TypeGraph.special_cache)
  * [BaseList](#algebra.TypeGraph.BaseList)
  * [TraitFlags](#algebra.TypeGraph.TraitFlags)
  * [VerifyAlgebraTree](#algebra.TypeGraph.VerifyAlgebraTree)
  * [PromoteFunc](#algebra.TypeGraph.PromoteFunc)
  * [FallbackFunc](#algebra.TypeGraph.FallbackFunc)
  * [default\_promote](#algebra.TypeGraph.default_promote)
  * [default\_fallback](#algebra.TypeGraph.default_fallback)
  * [TypeGraph](#algebra.TypeGraph.TypeGraph)
    * [\_initialized](#algebra.TypeGraph.TypeGraph._initialized)
    * [initialize](#algebra.TypeGraph.TypeGraph.initialize)
    * [register\_promote\_route](#algebra.TypeGraph.TypeGraph.register_promote_route)
    * [register\_fallback\_route](#algebra.TypeGraph.TypeGraph.register_fallback_route)
    * [get\_promote\_route](#algebra.TypeGraph.TypeGraph.get_promote_route)
    * [get\_fallback\_route](#algebra.TypeGraph.TypeGraph.get_fallback_route)
    * [RoutePromote](#algebra.TypeGraph.TypeGraph.RoutePromote)
    * [RouteFallback](#algebra.TypeGraph.TypeGraph.RouteFallback)
  * [bootstrap\_type\_graph](#algebra.TypeGraph.bootstrap_type_graph)
* [Utility](#algebra.Utility)
  * [inspect](#algebra.Utility.inspect)
  * [os](#algebra.Utility.os)
  * [IntEnum](#algebra.Utility.IntEnum)
  * [auto](#algebra.Utility.auto)
  * [DebugLevel](#algebra.Utility.DebugLevel)
    * [NODEBUG](#algebra.Utility.DebugLevel.NODEBUG)
    * [DEBUG\_REPORT](#algebra.Utility.DebugLevel.DEBUG_REPORT)
    * [DEBUG\_VERBOSE](#algebra.Utility.DebugLevel.DEBUG_VERBOSE)
    * [DEBUG\_FULL](#algebra.Utility.DebugLevel.DEBUG_FULL)
  * [WarningLevel](#algebra.Utility.WarningLevel)
    * [INFO](#algebra.Utility.WarningLevel.INFO)
    * [WARNING](#algebra.Utility.WarningLevel.WARNING)
    * [ALERT](#algebra.Utility.WarningLevel.ALERT)
    * [FATAL](#algebra.Utility.WarningLevel.FATAL)
  * [TRACE\_STRINGS](#algebra.Utility.TRACE_STRINGS)
  * [RuntimeConfig](#algebra.Utility.RuntimeConfig)
    * [DEBUG\_LEVEL](#algebra.Utility.RuntimeConfig.DEBUG_LEVEL)
    * [DEBUG\_CRITICAL](#algebra.Utility.RuntimeConfig.DEBUG_CRITICAL)
    * [WARNING\_LEVEL](#algebra.Utility.RuntimeConfig.WARNING_LEVEL)
  * [SetDebugLevel](#algebra.Utility.SetDebugLevel)
  * [SetWarningLevel](#algebra.Utility.SetWarningLevel)
  * [TRACE\_LOG](#algebra.Utility.TRACE_LOG)
  * [AlgebraVerifyFail](#algebra.Utility.AlgebraVerifyFail)
    * [\_\_init\_\_](#algebra.Utility.AlgebraVerifyFail.__init__)
    * [\_\_str\_\_](#algebra.Utility.AlgebraVerifyFail.__str__)
    * [output\_err\_info](#algebra.Utility.AlgebraVerifyFail.output_err_info)
    * [print\_full\_stack](#algebra.Utility.AlgebraVerifyFail.print_full_stack)
  * [verify](#algebra.Utility.verify)
* [WrapperEx](#algebra.WrapperEx)
  * [EuclideanTrait](#algebra.WrapperEx.EuclideanTrait)
  * [DivisionTrait](#algebra.WrapperEx.DivisionTrait)
  * [TraitFlags](#algebra.WrapperEx.TraitFlags)
  * [AlgebraicWrapper](#algebra.WrapperEx.AlgebraicWrapper)
  * [abstractmethod](#algebra.WrapperEx.abstractmethod)
  * [EuclideanWrapper](#algebra.WrapperEx.EuclideanWrapper)
    * [\_\_init\_\_](#algebra.WrapperEx.EuclideanWrapper.__init__)
  * [DivisionWrapper](#algebra.WrapperEx.DivisionWrapper)
    * [\_\_init\_\_](#algebra.WrapperEx.DivisionWrapper.__init__)
  * [CompWrapper](#algebra.WrapperEx.CompWrapper)
    * [\_\_init\_\_](#algebra.WrapperEx.CompWrapper.__init__)
    * [\_\_iter\_\_](#algebra.WrapperEx.CompWrapper.__iter__)
  * [EuclideanCompWrapper](#algebra.WrapperEx.EuclideanCompWrapper)
    * [\_\_init\_\_](#algebra.WrapperEx.EuclideanCompWrapper.__init__)
  * [DivisionCompWrapper](#algebra.WrapperEx.DivisionCompWrapper)
    * [\_\_init\_\_](#algebra.WrapperEx.DivisionCompWrapper.__init__)
* [WrapperFlags](#algebra.WrapperFlags)
  * [auto](#algebra.WrapperFlags.auto)
  * [FlagsEnum](#algebra.WrapperFlags.FlagsEnum)
  * [WrapperFlags](#algebra.WrapperFlags.WrapperFlags)
    * [UNNORMALIZED](#algebra.WrapperFlags.WrapperFlags.UNNORMALIZED)
    * [UNFALLBACK](#algebra.WrapperFlags.WrapperFlags.UNFALLBACK)
    * [UNSORTED](#algebra.WrapperFlags.WrapperFlags.UNSORTED)
    * [UNALIGNED\_FOR\_VARMAP](#algebra.WrapperFlags.WrapperFlags.UNALIGNED_FOR_VARMAP)

<a id="algebra"></a>

# `algebra`

<a id="algebra.AlgebraError"></a>

## `AlgebraError`

<a id="algebra.AlgebraVerifyFail"></a>

## `AlgebraVerifyFail`

<a id="algebra.DebugLevel"></a>

## `DebugLevel`

<a id="algebra.SetDebugLevel"></a>

## `SetDebugLevel`

<a id="algebra.Ring"></a>

## `Ring`

<a id="algebra.TypeFactory"></a>

## `TypeFactory`

<a id="algebra.TypeGraph"></a>

## `TypeGraph`

<a id="algebra.verify"></a>

## `verify`

<a id="algebra.*"></a>

## `*`

<a id="algebra.AlgebraicWrapper"></a>

## `AlgebraicWrapper`

<a id="algebra.WrapperEx"></a>

## `WrapperEx`

<a id="algebra.RingUtils"></a>

## `RingUtils`

<a id="algebra.MCD"></a>

## `MCD`

<a id="algebra.NilType"></a>

## `NilType`

<a id="algebra.IntType"></a>

## `IntType`

<a id="algebra.RatType"></a>

## `RatType`

<a id="algebra.RatCplxType"></a>

## `RatCplxType`

<a id="algebra.PolyType"></a>

## `PolyType`

<a id="algebra.PolyFracType"></a>

## `PolyFracType`

<a id="algebra.PolyEngine"></a>

## `PolyEngine`

<a id="algebra.PolyMath"></a>

## `PolyMath`

<a id="algebra.Reduction"></a>

## `Reduction`

<a id="algebra.__all__"></a>

#### `__all__`

<a id="algebra.AlgebraError"></a>

# `AlgebraError`

<a id="algebra.AlgebraError.Enum"></a>

## `Enum`

<a id="algebra.AlgebraError.auto"></a>

## `auto`

<a id="algebra.AlgebraError._ALGEBRA_BOOT_LOAD_COUNTER"></a>

#### `_ALGEBRA_BOOT_LOAD_COUNTER`

<a id="algebra.AlgebraError.AlgebraError"></a>

## `AlgebraError` Objects

```python
class AlgebraError(Enum)
```

[Specification - Self-Naming Token Exception Matrix - Production Certified]
Binds continuous, zero-based hardware-aligned integer error codes with matching 
token name string payloads seamlessly within standard, frozen Enum contracts.
Guarantees 100% deterministic O(1) error state resolution across language boundaries.
All generated members operate as immutable thread-safe singletons. Standard 
duplication pathways (__copy__, __deepcopy__) return the identical memory-managed 
singleton instance without reference leakage or duplicate allocation overhead.

<a id="algebra.AlgebraError.AlgebraError.__new__"></a>

#### `__new__`

```python
def __new__(cls, assigned_token_name: str)
```

<a id="algebra.AlgebraError.AlgebraError.code"></a>

#### `code`

```python
@property
def code() -> int
```

Gateway to extract the continuous underlying hardware integer error code.

<a id="algebra.AlgebraError.AlgebraError.msg"></a>

#### `msg`

```python
@property
def msg() -> str
```

Gateway to extract the self-naming string token variable payload.

<a id="algebra.AlgebraError.AlgebraError.FromCode"></a>

#### `FromCode`

```python
@staticmethod
def FromCode(raw_int_code: int)
```

<a id="algebra.AlgebraError.AlgebraError.__repr__"></a>

#### `__repr__`

```python
def __repr__() -> str
```

Returns the strict diagnostic print format for the O(1) error bus.

<a id="algebra.AlgebraError.AlgebraError.__str__"></a>

#### `__str__`

```python
def __str__() -> str
```

Returns the strict diagnostic print format for the O(1) error bus.

<a id="algebra.AlgebraError.AlgebraError.NO_ERROR"></a>

#### `NO_ERROR`

<a id="algebra.AlgebraError.AlgebraError.FALLBACK_FLAG_NOT_ALIGNED"></a>

#### `FALLBACK_FLAG_NOT_ALIGNED`

<a id="algebra.AlgebraError.AlgebraError.NORMALIZE_FLAG_NOT_ALIGNED"></a>

#### `NORMALIZE_FLAG_NOT_ALIGNED`

<a id="algebra.AlgebraError.AlgebraError.DOMAIN_NOT_ALIGNED"></a>

#### `DOMAIN_NOT_ALIGNED`

<a id="algebra.AlgebraError.AlgebraError.DOMAIN_CONFLICT"></a>

#### `DOMAIN_CONFLICT`

<a id="algebra.AlgebraError.AlgebraError.TRAIT_NOT_ALIGNED"></a>

#### `TRAIT_NOT_ALIGNED`

<a id="algebra.AlgebraError.AlgebraError.DIVIDE_BY_ZERO"></a>

#### `DIVIDE_BY_ZERO`

<a id="algebra.AlgebraError.AlgebraError.BAD_DEMOTION"></a>

#### `BAD_DEMOTION`

<a id="algebra.AlgebraError.AlgebraError.BAD_PROMOTION"></a>

#### `BAD_PROMOTION`

<a id="algebra.AlgebraError.AlgebraError.BAD_REDUCTION"></a>

#### `BAD_REDUCTION`

<a id="algebra.AlgebraError.AlgebraError.RING_COMPUTE_CHECK_FAILED"></a>

#### `RING_COMPUTE_CHECK_FAILED`

<a id="algebra.AlgebraError.AlgebraError.RING_COMPUTE_FAILED"></a>

#### `RING_COMPUTE_FAILED`

<a id="algebra.AlgebraError.AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED"></a>

#### `PARAM_CONSISTENCY_CHECK_FAILED`

<a id="algebra.AlgebraError.AlgebraError.TREE_CONSISTENCY_CHECK_FAILED"></a>

#### `TREE_CONSISTENCY_CHECK_FAILED`

<a id="algebra.AlgebraError.AlgebraError.TYPE_GRAPH_INIT_FAILED"></a>

#### `TYPE_GRAPH_INIT_FAILED`

<a id="algebra.AlgebraError.AlgebraError.TYPE_GRAPH_REG_FAILED"></a>

#### `TYPE_GRAPH_REG_FAILED`

<a id="algebra.AlgebraError.AlgebraError.TYPE_GRAPH_ROUTE_FAILED"></a>

#### `TYPE_GRAPH_ROUTE_FAILED`

<a id="algebra.AlgebraError.AlgebraError.BUILD_VMAP_FAILED"></a>

#### `BUILD_VMAP_FAILED`

<a id="algebra.AlgebraError.AlgebraError.VAR_MAP_NOT_SORTED"></a>

#### `VAR_MAP_NOT_SORTED`

<a id="algebra.AlgebraicWrapper"></a>

# `AlgebraicWrapper`

<a id="algebra.AlgebraicWrapper.annotations"></a>

## `annotations`

<a id="algebra.AlgebraicWrapper.abstractmethod"></a>

## `abstractmethod`

<a id="algebra.AlgebraicWrapper.RingType"></a>

## `RingType`

<a id="algebra.AlgebraicWrapper.*"></a>

## `*`

<a id="algebra.AlgebraicWrapper.WrapperFlags"></a>

## `WrapperFlags`

<a id="algebra.AlgebraicWrapper.special_cache"></a>

## `special_cache`

<a id="algebra.AlgebraicWrapper.AlgebraicWrapper"></a>

## `AlgebraicWrapper` Objects

```python
class AlgebraicWrapper(RingType)
```

Abstract backbone dictating the structural transformation lifecycle for nested mathematical kernels.
Why: Enforces strict invariants for state normalization, upward type coercion (promotion), 
and maximal structural collapse (fallback) across the algebraic DAG.

<a id="algebra.AlgebraicWrapper.AlgebraicWrapper.__init__"></a>

#### `__init__`

```python
def __init__()
```

<a id="algebra.AlgebraicWrapper.AlgebraicWrapper.normalize"></a>

#### `normalize`

```python
@abstractmethod
def normalize() -> None
```

Transforms internal node representations into their canonical mathematical forms.
Why: Executes in-place simplifications (e.g., polynomial term grouping) to ensure 
deterministic equality checks and prevent memory bloat.

<a id="algebra.AlgebraicWrapper.AlgebraicWrapper.promote"></a>

#### `promote`

```python
@abstractmethod
def promote(d: DomainLevel,
            cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]
```

Coerces the active payload up the coercion tower toward a specific target domain level.
Why: Ensures operands are topologically aligned before binary operations are executed.

<a id="algebra.AlgebraicWrapper.AlgebraicWrapper.fallback"></a>

#### `fallback`

```python
@abstractmethod
def fallback(cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]
```

Attempts to demote the active payload down to a lower, simpler mathematical domain.
Why: Executes &#x27;Maximal Collapse&#x27; to aggressively reclaim memory and simplify 
subsequent calculations (e.g., Rational(4,1) -&gt; Integer(4)).

<a id="algebra.AlgebraicWrapper.AlgebraicWrapper._dispatch_promotion_"></a>

#### `_dispatch_promotion_`

```python
@staticmethod
def _dispatch_promotion_(r: AlgebraicWrapper, d: DomainLevel,
                         promote_cache: special_cache) -> AlgebraicWrapper
```

Loops the promotion pipeline upward until the object satisfies the domain target.
[Deprecation Note]: Slated for removal once the O(1) TypeGraph matrix fully supersedes chain routing.

<a id="algebra.AlgebraicWrapper.AlgebraicWrapper._dispatch_fallback_"></a>

#### `_dispatch_fallback_`

```python
@staticmethod
def _dispatch_fallback_(
        r: AlgebraicWrapper, fallback_cache: special_cache
) -> tuple[AlgebraicWrapper, special_cache]
```

Loops the demotion pipeline downward until the node stabilizes into its simplest possible domain.
[Deprecation Note]: Slated for removal once the O(1) TypeGraph matrix fully supersedes chain routing.

<a id="algebra.BaseList"></a>

# `BaseList`

<a id="algebra.BaseList.annotations"></a>

## `annotations`

<a id="algebra.BaseList.get_trait_with_domain"></a>

## `get_trait_with_domain`

<a id="algebra.BaseList.BaseList"></a>

## `BaseList` Objects

```python
class BaseList()
```

A Persistent Data Structure representing the topological variable chain of a composite DAG.
Why: Maintains the dimensional hierarchy (e.g., x -&gt; y -&gt; z) for multi-variable polynomials.
Designed to be strictly immutable to prevent Aliasing Bugs across shared memory nodes.

<a id="algebra.BaseList.BaseList.__init__"></a>

#### `__init__`

```python
def __init__(domain: DomainLevel,
             base_d: DomainLevel,
             var_map=None,
             bases: BaseList = None)
```

<a id="algebra.BaseList.BaseList.__repr__"></a>

#### `__repr__`

```python
def __repr__() -> str
```

<a id="algebra.BaseList.BaseList.tail"></a>

#### `tail`

```python
@staticmethod
def tail()
```

Traverses the topological chain to locate the terminal base node.

<a id="algebra.BaseList.BaseList.get_copy"></a>

#### `get_copy`

```python
@staticmethod
def get_copy(base: BaseList = None) -> tuple[BaseList, BaseList]
```

Executes a highly optimized deep copy of the linked list up to a specified node.
Why: Enforces Immutability and Copy-On-Write (CoW) semantics. In a DAG-based CAS, 
topological chains are structurally shared. In-place mutation would cause catastrophic 
aliasing bugs across independent algebraic expressions.

Optimization: Bypasses Python&#x27;s heavy `copy.copy()` module in favor of direct 
constructor invocation, significantly reducing CPU cycle overhead.

<a id="algebra.BaseList.BaseList.__eq__"></a>

#### `__eq__`

```python
def __eq__(other: BaseList) -> bool
```

Evaluates strict structural isomorphism between two topological nodes.

<a id="algebra.BaseList.BaseList.equal_list"></a>

#### `equal_list`

```python
@staticmethod
def equal_list(other: BaseList, **kwargs) -> bool
```

Evaluates deep structural isomorphism across the entire topological chain.

<a id="algebra.BaseList.BaseList.zip"></a>

#### `zip`

```python
@staticmethod
def zip(l1: BaseList,
        l2: BaseList,
        traits: DomainLevel = 0) -> tuple[BaseList, BaseList]
```

Executes a topological zip operation to align two multi-variable base chains.
Why: Identifies the Lowest Common Ancestor (LCA) in the dimensional hierarchy, 
ensuring that binary operations (like addition) correctly align variables (e.g., x with x).

<a id="algebra.BaseList.BaseList.hinge"></a>

#### `hinge`

```python
@staticmethod
def hinge(other: BaseList, tail: BaseList = None) -> BaseList
```

Concatenates two topological chains using Persistent Data Structure principles.
Why: Copies the prefix (self) to prevent aliasing, but structurally shares the 
suffix (other), achieving optimal memory reuse without sacrificing immutability.

<a id="algebra.CommStruct"></a>

# `CommStruct`

<a id="algebra.CommStruct.OrderedDict"></a>

## `OrderedDict`

<a id="algebra.CommStruct.TypeVar"></a>

## `TypeVar`

<a id="algebra.CommStruct.Generic"></a>

## `Generic`

<a id="algebra.CommStruct.Optional"></a>

## `Optional`

<a id="algebra.CommStruct.Any"></a>

## `Any`

<a id="algebra.CommStruct.K"></a>

#### `K`

<a id="algebra.CommStruct.V"></a>

#### `V`

<a id="algebra.CommStruct.IdentityLRUCache"></a>

## `IdentityLRUCache` Objects

```python
class IdentityLRUCache(Generic[K, V])
```

Generic, identity-based (`is` / pointer-level) LRU cache pool.
Directly maps to C++ template: template &lt;typename Key, typename Value&gt; class IdentityLRUCache.

Why:

1. Pure Duck-Typing: Agnostic to concrete types; bypasses __hash__ and __eq__ completely.
2. Safe Memory Anchoring: Strongly references `key` inside the entry tuple (key, value)
   to permanently eliminate CPython&#x27;s memory ID reuse / allocator aliasing hazards.
3. Zero Circular Imports: Requires zero domain knowledge of Ring or AlgebraicWrapper.

<a id="algebra.CommStruct.IdentityLRUCache.__init__"></a>

#### `__init__`

```python
def __init__(capacity: int = 0)
```

<a id="algebra.CommStruct.IdentityLRUCache.get"></a>

#### `get`

```python
def get(key: K, default: Optional[V] = None) -> Optional[V]
```

Executes an O(1) identity lookup using physical pointer matching (`is`).

<a id="algebra.CommStruct.IdentityLRUCache.put"></a>

#### `put`

```python
def put(key: K, value: V) -> None
```

Inserts a key-value pair and enforces the strict LRU capacity ceiling.

<a id="algebra.CommStruct.IdentityLRUCache.clear"></a>

#### `clear`

```python
def clear() -> None
```

Flushes all entries and un-anchors all cached object references.

<a id="algebra.CommStruct.IdentityLRUCache.__len__"></a>

#### `__len__`

```python
def __len__() -> int
```

<a id="algebra.CommStruct.IdentityLRUCache.__contains__"></a>

#### `__contains__`

```python
def __contains__(key: K) -> bool
```

<a id="algebra.DomainLevel"></a>

# `DomainLevel`

<a id="algebra.DomainLevel.IntEnum"></a>

## `IntEnum`

<a id="algebra.DomainLevel.auto"></a>

## `auto`

<a id="algebra.DomainLevel.*"></a>

## `*`

<a id="algebra.DomainLevel.DomainLevel"></a>

## `DomainLevel` Objects

```python
class DomainLevel(IntEnum)
```

Defines the discrete, strictly ordered hierarchy of the algebraic coercion tower.
Why: Acts as the primary topological index for the TypeGraph adjacency matrix, 
enabling O(1) resolution of structural dominance and coercion routing.

<a id="algebra.DomainLevel.DomainLevel.NIL"></a>

#### `NIL`

The universal annihilator (Zero Ring)

<a id="algebra.DomainLevel.DomainLevel.INT"></a>

#### `INT`

The ring of integers (Z) - Characteristic 0

<a id="algebra.DomainLevel.DomainLevel.RAT"></a>

#### `RAT`

The field of rational fractions (Q)

<a id="algebra.DomainLevel.DomainLevel.CPLX"></a>

#### `CPLX`

The quadratic extension field of rationals (Q(i))

<a id="algebra.DomainLevel.DomainLevel.POLY"></a>

#### `POLY`

The polynomial ring extension over a base domain (R[x])

<a id="algebra.DomainLevel.DomainLevel.FRAC"></a>

#### `FRAC`

The field of fractions / rational functions (R(x))

<a id="algebra.DomainLevel.MAX_DOMAIN_LEVEL"></a>

#### `MAX_DOMAIN_LEVEL`

<a id="algebra.DomainLevel.MIN_DOMAIN_LEVEL"></a>

#### `MIN_DOMAIN_LEVEL`

<a id="algebra.DomainLevel.trait_dict"></a>

#### `trait_dict`

<a id="algebra.DomainLevel.div_struct_array"></a>

#### `div_struct_array`

<a id="algebra.DomainLevel.euclidean_offset_list"></a>

#### `euclidean_offset_list`

<a id="algebra.DomainLevel.division_offset_list"></a>

#### `division_offset_list`

<a id="algebra.DomainLevel.composite_offset_list"></a>

#### `composite_offset_list`

<a id="algebra.DomainLevel.trait_list"></a>

#### `trait_list`

<a id="algebra.DomainLevel.div_struct_map"></a>

#### `div_struct_map`

<a id="algebra.DomainLevel.get_trait_with_domain"></a>

#### `get_trait_with_domain`

```python
def get_trait_with_domain(d, trait) -> bool
```

Executes an O(1) bitmap lookup to verify if a domain level naturally supports a given trait.
Why: Bypasses expensive polymorphic type-checking (isinstance) during high-frequency AST evaluations.

<a id="algebra.DomainLevel.aquire_trait"></a>

#### `aquire_trait`

```python
def aquire_trait(d) -> TraitFlags
```

<a id="algebra.DomainLevel.get_domain_with_trait"></a>

#### `get_domain_with_trait`

```python
def get_domain_with_trait(start, trait)
```

Queries the offset lookup tables to find the closest higher domain satisfying the required trait.
Why: Accelerates the promotion pipeline by calculating the exact topological jump vector in O(1) time.

<a id="algebra.DomainLevel.has_div_element"></a>

#### `has_div_element`

```python
def has_div_element(d)
```

<a id="algebra.DomainLevel.setup_trait_list"></a>

#### `setup_trait_list`

```python
def setup_trait_list(trait)
```

Generates dual optimized lookup tables: a boolean capability map and a contiguous offset coercion map.
Why: Employs a backward propagation scan during module initialization to pre-compile 
structural dominance vectors, ensuring zero-cost abstraction during runtime.

<a id="algebra.DomainLevel.setup_trait_map"></a>

#### `setup_trait_map`

```python
def setup_trait_map()
```

<a id="algebra.DomainLevel.setup_div_struct_map"></a>

#### `setup_div_struct_map`

```python
def setup_div_struct_map()
```

<a id="algebra.FlagsEnum"></a>

# `FlagsEnum`

<a id="algebra.FlagsEnum.IntEnum"></a>

## `IntEnum`

<a id="algebra.FlagsEnum.auto"></a>

## `auto`

<a id="algebra.FlagsEnum.FlagsEnum"></a>

## `FlagsEnum` Objects

```python
class FlagsEnum(IntEnum)
```

An abstract IntEnum variant generating strictly orthogonal power-of-two bitmasks.
Why: Enables highly efficient, lock-free bitwise state tracking (AND, OR, NOT) 
for algebraic pipelines, optimizing memory footprint and CPU cache line utilization.

<a id="algebra.GaussianInt"></a>

# `GaussianInt`

<a id="algebra.GaussianInt.annotations"></a>

## `annotations`

<a id="algebra.GaussianInt.AlgebraError"></a>

## `AlgebraError`

<a id="algebra.GaussianInt.verify"></a>

## `verify`

<a id="algebra.GaussianInt.ReductionIntf"></a>

## `ReductionIntf`

<a id="algebra.GaussianInt.GaussianInt"></a>

## `GaussianInt` Objects

```python
class GaussianInt(ReductionIntf)
```

Concrete representation of Gaussian integers (Z[i]), the Euclidean domain of
complex numbers whose real and imaginary parts are both rational integers.

<a id="algebra.GaussianInt.GaussianInt.__init__"></a>

#### `__init__`

```python
def __init__(nRe: int, nIm: int)
```

<a id="algebra.GaussianInt.GaussianInt.__repr__"></a>

#### `__repr__`

```python
def __repr__() -> str
```

Returns the canonical string formatting of the Gaussian integer, isolating pure reals when applicable.

<a id="algebra.GaussianInt.GaussianInt.__add__"></a>

#### `__add__`

```python
def __add__(other: GaussianInt) -> GaussianInt
```

Implements component-wise addition over the ring of Gaussian integers Z[i].

<a id="algebra.GaussianInt.GaussianInt.__sub__"></a>

#### `__sub__`

```python
def __sub__(other: GaussianInt) -> GaussianInt
```

Implements component-wise subtraction over the ring of Gaussian integers Z[i].

<a id="algebra.GaussianInt.GaussianInt.__mul__"></a>

#### `__mul__`

```python
def __mul__(other: GaussianInt) -> GaussianInt
```

Implements exact Gaussian integer multiplication adhering to i^2 = -1.

<a id="algebra.GaussianInt.GaussianInt.__neg__"></a>

#### `__neg__`

```python
def __neg__() -> GaussianInt
```

Computes the unique additive inverse element by negating both real and imaginary parts.

<a id="algebra.GaussianInt.GaussianInt.__eq__"></a>

#### `__eq__`

```python
def __eq__(other: GaussianInt) -> bool
```

Verifies structural and value equality across real and imaginary integer components.

<a id="algebra.GaussianInt.GaussianInt.is_unit"></a>

#### `is_unit`

```python
def is_unit()
```

Returns True iff the Gaussian norm (a^2 + b^2) equals 1 (i.e., +/-1 or +/-i).

<a id="algebra.GaussianInt.GaussianInt._get_div_struct_"></a>

#### `_get_div_struct_`

```python
def _get_div_struct_() -> div_struct
```

<a id="algebra.GaussianInt.GaussianInt._get_num_den_"></a>

#### `_get_num_den_`

```python
def _get_num_den_() -> div_num_den
```

<a id="algebra.GaussianInt.GaussianInt._idivmod_nearest_"></a>

#### `_idivmod_nearest_`

```python
@staticmethod
def _idivmod_nearest_(a: int, b: int) -> tuple[int, int]
```

<a id="algebra.GaussianInt.GaussianInt.__divmod__"></a>

#### `__divmod__`

```python
def __divmod__(other: GaussianInt) -> tuple[GaussianInt, GaussianInt]
```

<a id="algebra.GaussianInt.GaussianInt.__floordiv__"></a>

#### `__floordiv__`

```python
def __floordiv__(other: GaussianInt) -> GaussianInt
```

Extracts the quotient by explicitly invoking the core __divmod__ contract.

<a id="algebra.GaussianInt.GaussianInt.__mod__"></a>

#### `__mod__`

```python
def __mod__(other: GaussianInt) -> GaussianInt
```

Extracts the remainder by explicitly invoking the core __divmod__ contract.

<a id="algebra.GaussianInt.GaussianInt.__bool__"></a>

#### `__bool__`

```python
def __bool__() -> bool
```

Evaluates to False only if both the real and imaginary rational parts represent mathematical zeros.

<a id="algebra.IntType"></a>

# `IntType`

<a id="algebra.IntType.annotations"></a>

## `annotations`

<a id="algebra.IntType.AlgebraError"></a>

## `AlgebraError`

<a id="algebra.IntType.verify"></a>

## `verify`

<a id="algebra.IntType.div_struct"></a>

## `div_struct`

<a id="algebra.IntType.div_num_den"></a>

## `div_num_den`

<a id="algebra.IntType.AlgebraicWrapper"></a>

## `AlgebraicWrapper`

<a id="algebra.IntType.EuclideanWrapper"></a>

## `EuclideanWrapper`

<a id="algebra.IntType.DomainLevel"></a>

## `DomainLevel`

<a id="algebra.IntType.WrapperFlags"></a>

## `WrapperFlags`

<a id="algebra.IntType.TypeFactory"></a>

## `TypeFactory`

<a id="algebra.IntType.TypeGraph"></a>

## `TypeGraph`

<a id="algebra.IntType.IntType"></a>

## `IntType` Objects

```python
class IntType(EuclideanWrapper)
```

Concrete representation of rational integers (Z) at Level 1 (INT) of the algebraic tower.
Why: Wraps arbitrary-precision integers as immutable algebraic kernels, providing 
the foundational Euclidean Domain (Characteristic 0) for all higher-level field extensions.

<a id="algebra.IntType.IntType.__init__"></a>

#### `__init__`

```python
def __init__(n: int)
```

<a id="algebra.IntType.IntType.__repr__"></a>

#### `__repr__`

```python
def __repr__() -> str
```

Returns the canonical decimal string representation of the rational integer.

<a id="algebra.IntType.IntType.__add__"></a>

#### `__add__`

```python
def __add__(other: IntType) -> IntType
```

Implements standard rational integer addition over Z.

<a id="algebra.IntType.IntType.__sub__"></a>

#### `__sub__`

```python
def __sub__(other: IntType) -> IntType
```

Implements standard rational integer subtraction over Z.

<a id="algebra.IntType.IntType.__mul__"></a>

#### `__mul__`

```python
def __mul__(other: IntType) -> IntType
```

Implements standard rational integer multiplication over Z.

<a id="algebra.IntType.IntType.__neg__"></a>

#### `__neg__`

```python
def __neg__() -> IntType
```

Computes the exact additive inverse (-n) of the rational integer.

<a id="algebra.IntType.IntType.__eq__"></a>

#### `__eq__`

```python
def __eq__(other: IntType) -> bool
```

Verifies strict value equality between two rational integers.

<a id="algebra.IntType.IntType.__divmod__"></a>

#### `__divmod__`

```python
def __divmod__(other: IntType) -> tuple[IntType, IntType]
```

The primary calculation engine for simultaneous quotient and remainder extraction over Z.
Why: Evaluates both targets in a single CPU instruction loop to minimize algebraic 
allocation overhead and prevent redundant AST traversals.

<a id="algebra.IntType.IntType.__bool__"></a>

#### `__bool__`

```python
def __bool__() -> bool
```

Evaluates to False if the element represents the logical integer zero additive identity.

<a id="algebra.IntType.IntType.is_one"></a>

#### `is_one`

```python
def is_one() -> bool
```

<a id="algebra.IntType.IntType.is_unit"></a>

#### `is_unit`

```python
def is_unit() -> bool
```

<a id="algebra.IntType.IntType._get_div_struct_"></a>

#### `_get_div_struct_`

```python
def _get_div_struct_() -> div_struct
```

Get the inner algebraic fractional structure of this ring type,
includes numerator and denominator

<a id="algebra.IntType.IntType._get_num_den_"></a>

#### `_get_num_den_`

```python
def _get_num_den_() -> div_num_den
```

Get the inner algebraic fractional structure of this ring type,
includes numerator and denominator

<a id="algebra.IntType.IntType.normalize"></a>

#### `normalize`

```python
def normalize() -> None
```

Integers are inherently canonical.
Why: Clears the unnormalized tracking bitmask in O(1) time without memory mutation.

<a id="algebra.IntType.IntType.promote"></a>

#### `promote`

```python
def promote(d: DomainLevel,
            cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]
```

Delegates upward coercion to the O(1) TypeGraph routing matrix.

<a id="algebra.IntType.IntType.fallback"></a>

#### `fallback`

```python
def fallback(cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]
```

Delegates maximal structural collapse to the O(1) TypeGraph routing matrix.

<a id="algebra.MCD"></a>

# `MCD`

<a id="algebra.MCD.mcd"></a>

#### `mcd`

```python
def mcd(r1, r2)
```

Computes the Greatest Common Divisor (GCD) using a generalized Euclidean algorithm.
Why: Utilizes duck-typing polymorphism via the modulo operator (%) to seamlessly 
support both Python&#x27;s built-in integers and custom Euclidean ring wrapper elements 
without requiring explicit type casting.

<a id="algebra.MCD.lcm"></a>

#### `lcm`

```python
def lcm(r1, r2)
```

Computes the Least Common Multiple (LCM) using the mcd function defined above.
Safely guards against division by zero when gcd(0, 0) == 0.

<a id="algebra.NilType"></a>

# `NilType`

<a id="algebra.NilType.annotations"></a>

## `annotations`

<a id="algebra.NilType.AlgebraError"></a>

## `AlgebraError`

<a id="algebra.NilType.verify"></a>

## `verify`

<a id="algebra.NilType.AlgebraicWrapper"></a>

## `AlgebraicWrapper`

<a id="algebra.NilType.DomainLevel"></a>

## `DomainLevel`

<a id="algebra.NilType.TypeFactory"></a>

## `TypeFactory`

<a id="algebra.NilType.NilType"></a>

## `NilType` Objects

```python
class NilType(AlgebraicWrapper)
```

The universal zero element (annihilator) representing the Trivial Ring.
Why: Implements the Singleton pattern to ensure system-wide uniqueness. This allows 
the CAS engine to perform ultra-fast O(1) identity checks (`is` operator) instead of 
deep value comparisons when evaluating mathematical zeros across the DAG.

<a id="algebra.NilType.NilType._instance"></a>

#### `_instance`

<a id="algebra.NilType.NilType._initialized"></a>

#### `_initialized`

<a id="algebra.NilType.NilType.__init__"></a>

#### `__init__`

```python
def __init__()
```

Guards instance initialization to preserve strict immutable state properties.

<a id="algebra.NilType.NilType.__new__"></a>

#### `__new__`

```python
def __new__(cls)
```

Enforces the Singleton memory layout to guarantee pointer-level equality.

<a id="algebra.NilType.NilType.__repr__"></a>

#### `__repr__`

```python
def __repr__()
```

Returns the canonical string representation of the universal zero element.

<a id="algebra.NilType.NilType.__add__"></a>

#### `__add__`

```python
def __add__(other)
```

Evaluates the additive identity axiom: 0 + x = x over any algebraic domain.

<a id="algebra.NilType.NilType.__sub__"></a>

#### `__sub__`

```python
def __sub__(other)
```

Evaluates the subtraction axiom against the zero identity: 0 - x = -x.

<a id="algebra.NilType.NilType.__mul__"></a>

#### `__mul__`

```python
def __mul__(other)
```

Evaluates the multiplicative annihilator axiom: 0 * x = 0 across all structural tiers.

<a id="algebra.NilType.NilType.__neg__"></a>

#### `__neg__`

```python
def __neg__()
```

The additive inverse of zero is structurally symmetric and maps to itself.

<a id="algebra.NilType.NilType.__eq__"></a>

#### `__eq__`

```python
def __eq__(other) -> bool
```

Evaluates semantic truthiness.
Why: Any element that mathematically reduces to zero is considered equal to Nil.

<a id="algebra.NilType.NilType.__bool__"></a>

#### `__bool__`

```python
def __bool__()
```

Marks this specific node as the global logical zero representation.

<a id="algebra.NilType.NilType.normalize"></a>

#### `normalize`

```python
def normalize() -> None
```

Nil is structurally irreducible; asserts clean flag states in O(1) time.

<a id="algebra.NilType.NilType.promote"></a>

#### `promote`

```python
def promote(d: DomainLevel,
            cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]
```

Acts as a topological sink; escalation rules are completely bypassed by the outer Ring.

<a id="algebra.NilType.NilType.fallback"></a>

#### `fallback`

```python
def fallback(cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]
```

Nil sits at the absolute base of the coercion tower and cannot undergo further demotion.

<a id="algebra.PolyEngine"></a>

# `PolyEngine`

<a id="algebra.PolyEngine.annotations"></a>

## `annotations`

<a id="algebra.PolyEngine.AlgebraError"></a>

## `AlgebraError`

<a id="algebra.PolyEngine.verify"></a>

## `verify`

<a id="algebra.PolyEngine.DebugLevel"></a>

## `DebugLevel`

<a id="algebra.PolyEngine.RuntimeConfig"></a>

## `RuntimeConfig`

<a id="algebra.PolyEngine.BaseList"></a>

## `BaseList`

<a id="algebra.PolyEngine.Ring"></a>

## `Ring`

<a id="algebra.PolyEngine.DomainLevel"></a>

## `DomainLevel`

<a id="algebra.PolyEngine.TraitFlags"></a>

## `TraitFlags`

<a id="algebra.PolyEngine.CalcFullBaseChain"></a>

#### `CalcFullBaseChain`

```python
def CalcFullBaseChain(node: AlgebraicWrapper,
                      bases_extra: BaseList = None,
                      **kwargs) -> tuple[BaseList, BaseList]
```

Traverses the composite DAG to extract the complete topological variable chain.
Why: Required to dynamically reconstruct the multi-variable dimensions (BaseList) 
during cross-domain promotion and topological alignment.

<a id="algebra.PolyEngine._push_in_stack_"></a>

#### `_push_in_stack_`

```python
def _push_in_stack_(base: BaseList,
                    l: list[BaseList],
                    index: int,
                    delim: int,
                    collect_varmap: bool = False) -> tuple[int, int]
```

Pushes a topological base level into the verification stack.
Why: Acts as the state transition function for the Deterministic Finite Automaton (DFA) 
validating the structural integrity of the DAG.

<a id="algebra.PolyEngine._pop_back_stack_"></a>

#### `_pop_back_stack_`

```python
def _pop_back_stack_(l: list[BaseList], index: int,
                     delim: int) -> tuple[int, int]
```

Pops a topological base level from the DFA verification stack.

<a id="algebra.PolyEngine._sub_verify_tree_"></a>

#### `_sub_verify_tree_`

```python
def _sub_verify_tree_(l: list[BaseList],
                      index: int,
                      delim: int,
                      node: AlgebraicWrapper,
                      bases_extra: BaseList,
                      collect_varmap: bool = False) -> tuple[int, int]
```

Executes a Depth-First Search (DFS) to verify the structural consistency of the DAG.
Why: Prevents cyclic dependencies and dimension mismatches from corrupting memory 
during complex algebraic evaluations.

<a id="algebra.PolyEngine.VerifyAlgebraTree"></a>

#### `VerifyAlgebraTree`

```python
def VerifyAlgebraTree(node: AlgebraicWrapper,
                      bases_extra: BaseList = None,
                      verify_varmap: bool = False,
                      output_full_varmap: bool = False) -> BaseList
```

<a id="algebra.PolyEngine.CalcFullBaseChainOnRing"></a>

#### `CalcFullBaseChainOnRing`

```python
def CalcFullBaseChainOnRing(ring: Ring, **kwargs) -> tuple[BaseList, BaseList]
```

<a id="algebra.PolyEngine.VerifyAlgebraTreeOnRing"></a>

#### `VerifyAlgebraTreeOnRing`

```python
def VerifyAlgebraTreeOnRing(ring: Ring, verify_varmap: bool = False)
```

<a id="algebra.PolyFracType"></a>

# `PolyFracType`

<a id="algebra.PolyFracType.annotations"></a>

## `annotations`

<a id="algebra.PolyFracType.AlgebraError"></a>

## `AlgebraError`

<a id="algebra.PolyFracType.verify"></a>

## `verify`

<a id="algebra.PolyFracType.RuntimeConfig"></a>

## `RuntimeConfig`

<a id="algebra.PolyFracType.DebugLevel"></a>

## `DebugLevel`

<a id="algebra.PolyFracType.AlgebraicWrapper"></a>

## `AlgebraicWrapper`

<a id="algebra.PolyFracType.DivisionCompWrapper"></a>

## `DivisionCompWrapper`

<a id="algebra.PolyFracType.div_struct"></a>

## `div_struct`

<a id="algebra.PolyFracType.div_num_den"></a>

## `div_num_den`

<a id="algebra.PolyFracType.DomainLevel"></a>

## `DomainLevel`

<a id="algebra.PolyFracType.WrapperFlags"></a>

## `WrapperFlags`

<a id="algebra.PolyFracType.TraitFlags"></a>

## `TraitFlags`

<a id="algebra.PolyFracType.BaseList"></a>

## `BaseList`

<a id="algebra.PolyFracType.*"></a>

## `*`

<a id="algebra.PolyFracType.*"></a>

## `*`

<a id="algebra.PolyFracType.*"></a>

## `*`

<a id="algebra.PolyFracType.TypeFactory"></a>

## `TypeFactory`

<a id="algebra.PolyFracType.TypeGraph"></a>

## `TypeGraph`

<a id="algebra.PolyFracType.PolyFracInitStructure"></a>

## `PolyFracInitStructure` Objects

```python
class PolyFracInitStructure()
```

Transient initialization descriptor pairing factor lists for numerator and denominator
with scheduled index pairs for targeted pairwise GCD cancellation prior to expansion.
Why: Prevents intermediate polynomial degree swell by cancelling common factors early.

<a id="algebra.PolyFracType.PolyFracInitStructure.__init__"></a>

#### `__init__`

```python
def __init__(num_list: list[CompRing], den_list: list[CompRing],
             reduce_idx_pair_list: list[tuple[int, int]])
```

<a id="algebra.PolyFracType.PolyFracType"></a>

## `PolyFracType` Objects

```python
class PolyFracType(DivisionCompWrapper)
```

Concrete representation of a Field of Rational Functions (R(x)) at Level 5 (FRAC).
Why: Manages a division ring over a composite topology. Enforces strict structural 
isomorphism between the numerator and denominator DAGs.

<a id="algebra.PolyFracType.PolyFracType.__init__"></a>

#### `__init__`

```python
def __init__(base_d: DomainLevel,
             num: CompRing,
             den: CompRing,
             reduce_pairs: PolyFracInitStructure = None)
```

<a id="algebra.PolyFracType.PolyFracType.__repr__"></a>

#### `__repr__`

```python
def __repr__() -> str
```

Returns the canonical string formatting of R(x).

<a id="algebra.PolyFracType.PolyFracType.__iter__"></a>

#### `__iter__`

```python
def __iter__()
```

Yields internal numerator and denominator sub-nodes for DAG traversal.

<a id="algebra.PolyFracType.PolyFracType.__add__"></a>

#### `__add__`

```python
def __add__(other: PolyFracType) -> PolyFracType
```

Implements rational function addition with scheduled cross-denominator GCD reductions.

<a id="algebra.PolyFracType.PolyFracType.__sub__"></a>

#### `__sub__`

```python
def __sub__(other: PolyFracType) -> PolyFracType
```

Implements rational function subtraction with scheduled cross-denominator GCD reductions.

<a id="algebra.PolyFracType.PolyFracType.__mul__"></a>

#### `__mul__`

```python
def __mul__(other: PolyFracType) -> PolyFracType
```

Implements rational function multiplication with cross-pair GCD cancellation.

<a id="algebra.PolyFracType.PolyFracType.__neg__"></a>

#### `__neg__`

```python
def __neg__() -> PolyFracType
```

Computes the unique additive inverse element of R(x).

<a id="algebra.PolyFracType.PolyFracType.__eq__"></a>

#### `__eq__`

```python
def __eq__(other: PolyFracType) -> bool
```

Verifies structural and semantic value equality across canonical R(x) elements.

<a id="algebra.PolyFracType.PolyFracType.__truediv__"></a>

#### `__truediv__`

```python
def __truediv__(other: PolyFracType) -> PolyFracType
```

Executes exact rational function division (A/B) / (C/D) = (A*D) / (B*C),
scheduling cross-pair GCD reductions (A with C, D with B) prior to multiplication.

<a id="algebra.PolyFracType.PolyFracType.__bool__"></a>

#### `__bool__`

```python
def __bool__() -> bool
```

Evaluates to False iff the numerator represents the mathematical zero polynomial.

<a id="algebra.PolyFracType.PolyFracType.is_one"></a>

#### `is_one`

```python
def is_one() -> bool
```

Returns True iff both numerator and denominator are equal to unity.

<a id="algebra.PolyFracType.PolyFracType.is_unit"></a>

#### `is_unit`

```python
def is_unit() -> bool
```

Returns True iff the fraction reduces to a unit in the underlying polynomial ring.

<a id="algebra.PolyFracType.PolyFracType._get_div_struct_"></a>

#### `_get_div_struct_`

```python
def _get_div_struct_() -> div_struct
```

Provides the fractional decomposition blueprint for rational functions used as coefficients.
Why: Enables nested multivariate polynomial reduction to extract common numerator/denominator 
polynomial factors across coefficient towers.

<a id="algebra.PolyFracType.PolyFracType._get_num_den_"></a>

#### `_get_num_den_`

```python
def _get_num_den_() -> div_num_den
```

Exposes the promoted polynomial numerator and denominator kernels of this rational function.

<a id="algebra.PolyFracType.PolyFracType.fake_create_var_map"></a>

#### `fake_create_var_map`

```python
def fake_create_var_map()
```

Assigns an empty placeholder var_map; actual variable topologies live in num and den.

<a id="algebra.PolyFracType.PolyFracType.final_adjust_den"></a>

#### `final_adjust_den`

```python
def final_adjust_den()
```

Normalizes the denominator sign or divides out non-composite field denominators.

<a id="algebra.PolyFracType.PolyFracType.normalize"></a>

#### `normalize`

```python
def normalize() -> None
```

Reduces numerator/denominator pairs to coprime canonical form and eliminates zero numerators.

<a id="algebra.PolyFracType.PolyFracType.promote"></a>

#### `promote`

```python
def promote(d: DomainLevel,
            cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]
```

Escalates the R(x) element up the algebraic coercion tower (e.g., embedding into a higher POLY or FRAC tier).
Delegates routing and instantiation to TypeGraph to maintain decoupling.

<a id="algebra.PolyFracType.PolyFracType.fallback"></a>

#### `fallback`

```python
def fallback(cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]
```

Collapses the rational function down to a pure polynomial (POLY) when the denominator reduces to unity.
Bypasses allocations by returning the underlying numerator wrappernode directly.

<a id="algebra.PolyMath"></a>

# `PolyMath`

<a id="algebra.PolyMath.annotations"></a>

## `annotations`

<a id="algebra.PolyMath.List"></a>

## `List`

<a id="algebra.PolyMath.Tuple"></a>

## `Tuple`

<a id="algebra.PolyMath.AlgebraError"></a>

## `AlgebraError`

<a id="algebra.PolyMath.verify"></a>

## `verify`

<a id="algebra.PolyMath.DomainLevel"></a>

## `DomainLevel`

<a id="algebra.PolyMath.TraitFlags"></a>

## `TraitFlags`

<a id="algebra.PolyMath.VarMgr"></a>

## `VarMgr` Objects

```python
class VarMgr()
```

Hardware-like variable topology manager.
Orchestrates symbol layer synchronization and memory slot allocation.

<a id="algebra.PolyMath.VarMgr.UnionMap"></a>

#### `UnionMap`

```python
@staticmethod
def UnionMap(vmap1: List[str], vmap2: List[str]) -> List[str]
```

Computes the sorted union of unique variable symbols in O(N log N) time.

<a id="algebra.PolyMath.VarMgr.IntersectMap"></a>

#### `IntersectMap`

```python
@staticmethod
def IntersectMap(vmap1: List[str], vmap2: List[str]) -> List[str]
```

Computes the sorted intersection of overlapping variable symbols in O(N log N) time.

<a id="algebra.PolyMath.VarMgr.BuildTransientMap"></a>

#### `BuildTransientMap`

```python
@staticmethod
def BuildTransientMap(from_map: List[str], to_map: List[str]) -> List[int]
```

Pre-computes a flat integer look-up table mapping old indices to the new aligned bus.

<a id="algebra.PolyMath.VarMgr.BuildVarMap"></a>

#### `BuildVarMap`

```python
@staticmethod
def BuildVarMap(varmap1: List[str],
                varmap2: List[str]) -> Tuple[List[str], List[int], List[int]]
```

Establishes full variable alignment by binding transient jumpers together.

<a id="algebra.PolyMath.VarMgr.ReduceVarMap"></a>

#### `ReduceVarMap`

```python
@staticmethod
def ReduceVarMap(poly: List[List], varmap: List[str]) -> Tuple[int]
```

Returns a boolean mask indicating which variables in varmap have non-zero exponents.

<a id="algebra.PolyMath.PolyMath"></a>

## `PolyMath` Objects

```python
class PolyMath()
```

Central processing array managing multidimensional algebraic reductions.
Enforces strict data cache boundary limits to protect single-threaded memory lanes.

<a id="algebra.PolyMath.PolyMath.MAX_FLAT_MUL_ITER_ITEM_CNT"></a>

#### `MAX_FLAT_MUL_ITER_ITEM_CNT`

<a id="algebra.PolyMath.PolyMath.SetMulWindowSize"></a>

#### `SetMulWindowSize`

```python
@staticmethod
def SetMulWindowSize(n: int) -> None
```

Dynamically recalibrates the sliding window size for chunked batching.

<a id="algebra.PolyMath.PolyMath.IterExpandMul"></a>

#### `IterExpandMul`

```python
@staticmethod
def IterExpandMul(a: List, b: List)
```

SPECIFICATION - Adaptive Performance Gate:
Bypasses heavy bounding loops for standard operations under the 256 threshold.
Triggers a deterministic Cauchy diagonal sliding window for combinatorial safety.

<a id="algebra.PolyMath.PolyMath._gen_remapped_pow_tuple_"></a>

#### `_gen_remapped_pow_tuple_`

```python
@staticmethod
def _gen_remapped_pow_tuple_(pow_tuple: Tuple, maplist: List[int],
                             remap_cnt: int) -> Tuple
```

Projects old low-dimensional power tuples onto the high-dimensional synchronized bus.

<a id="algebra.PolyMath.PolyMath._mul_combine_pow_tuple_"></a>

#### `_mul_combine_pow_tuple_`

```python
@staticmethod
def _mul_combine_pow_tuple_(pow1: Tuple, pow2: Tuple, map1: List[int],
                            map2: List[int], map_cnt: int) -> Tuple
```

Collapses multidimensional vector fields into unified Kronecker index reflections.

<a id="algebra.PolyMath.PolyMath._remapped_pred_key_"></a>

#### `_remapped_pred_key_`

```python
@staticmethod
def _remapped_pred_key_(m: List[int],
                        n: int,
                        inverted: bool,
                        chk_like_terms=True)
```

<a id="algebra.PolyMath.PolyMath.SortPolynomialTerms"></a>

#### `SortPolynomialTerms`

```python
@staticmethod
def SortPolynomialTerms(term_list: List[List],
                        maplist: List[int] = None,
                        remap_cnt: int = None,
                        chk_like_terms: bool = True) -> List[List]
```

SPECIFICATION - Hierarchical Predication Sorter:
Orders polynomial terms into a rigid layout using a 3-tiered dominance key.
Forces constant zero terms to automatically settle at the absolute tail of the vector array.

<a id="algebra.PolyMath.PolyMath.NilTermContainer"></a>

## `NilTermContainer` Objects

```python
class NilTermContainer()
```

<a id="algebra.PolyMath.PolyMath.NilTermContainer.__init__"></a>

#### `__init__`

```python
def __init__()
```

<a id="algebra.PolyMath.PolyMath.IterList"></a>

## `IterList` Objects

```python
class IterList()
```

<a id="algebra.PolyMath.PolyMath.IterList.__init__"></a>

#### `__init__`

```python
def __init__(poly: List[List], map: List[int], map_cnt: int, _pow: Tuple[int],
             leading_coeff)
```

<a id="algebra.PolyMath.PolyMath.IterList.set_param"></a>

#### `set_param`

```python
def set_param(poly: List[List], map: List[int], map_cnt: int, _pow: Tuple[int],
              leading_coeff) -> None
```

<a id="algebra.PolyMath.PolyMath.IterList.length"></a>

#### `length`

```python
def length()
```

<a id="algebra.PolyMath.PolyMath.IterList.__bool__"></a>

#### `__bool__`

```python
def __bool__()
```

<a id="algebra.PolyMath.PolyMath.IterList.__getitem__"></a>

#### `__getitem__`

```python
def __getitem__(i: int)
```

<a id="algebra.PolyMath.PolyMath.IterList.fetch"></a>

#### `fetch`

```python
def fetch() -> Tuple
```

<a id="algebra.PolyMath.PolyMath.MergeTerms"></a>

#### `MergeTerms`

```python
@staticmethod
def MergeTerms(poly1: PolyMath.IterList,
               poly2: PolyMath.IterList,
               add_sub: bool = True,
               **kwargs) -> List[List]
```

<a id="algebra.PolyMath.PolyMath.CombineTerms"></a>

#### `CombineTerms`

```python
@staticmethod
def CombineTerms(poly: List[List]) -> None
```

SPECIFICATION - Half-Open Interval Slice Assignment Pipeline:
Collapses sequential identical exponents using an adaptive start-offset summation gate.
Aggressively wipes out mathematical zeroes while ensuring zero-polynomial anchors.

<a id="algebra.PolyMath.PolyMath.PreStream"></a>

#### `PreStream`

```python
@staticmethod
def PreStream(termlst1: List[List],
              termlst2: List[List],
              varmap1: List[str],
              varmap2: List[str],
              sort_list: bool = True) -> Tuple
```

Aligns variable maps for two polynomials and optionally re-sorts terms under the unified bus.

<a id="algebra.PolyMath.PolyMath.MergingAddition"></a>

#### `MergingAddition`

```python
@staticmethod
def MergingAddition(termlst1: List[List],
                    termlst2: List[List],
                    varmap1: List[str],
                    varmap2: List[str],
                    sort_list: bool = True) -> Tuple[List[List]]
```

Executes O(N + M) two-way merge addition over aligned polynomial term streams.

<a id="algebra.PolyMath.PolyMath.MergingSubtraction"></a>

#### `MergingSubtraction`

```python
@staticmethod
def MergingSubtraction(termlst1: List[List],
                       termlst2: List[List],
                       varmap1: List[str],
                       varmap2: List[str],
                       sort_list: bool = True) -> Tuple[List[List]]
```

Executes O(N + M) two-way merge subtraction over aligned polynomial term streams.

<a id="algebra.PolyMath.PolyMath.StreamingMultiplication"></a>

#### `StreamingMultiplication`

```python
@staticmethod
def StreamingMultiplication(
        termlst1: List[List],
        termlst2: List[List],
        varmap1: List[str],
        varmap2: List[str],
        sort_list: bool = True) -> Tuple[List[List], List[str], bool]
```

SPECIFICATION - Chunked Batching Stream Multiplexor:
Executes high-density polynomial multiplication under a bounded intermediate buffer ceiling.
Flushes sorted/combined half-products periodically to bound intermediate memory overhead.
Decouples the final normalization pass back to PolyType constructor via the `combined` flag.

<a id="algebra.PolyMath.PolyMath.StreamingDivision"></a>

#### `StreamingDivision`

```python
@staticmethod
def StreamingDivision(
        base_trait: TraitFlags,
        termlst1: List[List],
        termlst2: List[List],
        varmap1: List[str],
        varmap2: List[str],
        sort_list: bool = True) -> Tuple[List[List], List[List], List[str]]
```

Executes multivariate polynomial division with remainder over either a Field (DIVISION)
or a Euclidean Domain (EUCLIDEAN) base ring, returning (quotient, remainder, unified_var_map).

<a id="algebra.PolyType"></a>

# `PolyType`

<a id="algebra.PolyType.annotations"></a>

## `annotations`

<a id="algebra.PolyType.AlgebraError"></a>

## `AlgebraError`

<a id="algebra.PolyType.verify"></a>

## `verify`

<a id="algebra.PolyType.DebugLevel"></a>

## `DebugLevel`

<a id="algebra.PolyType.RuntimeConfig"></a>

## `RuntimeConfig`

<a id="algebra.PolyType.AlgebraicWrapper"></a>

## `AlgebraicWrapper`

<a id="algebra.PolyType.EuclideanCompWrapper"></a>

## `EuclideanCompWrapper`

<a id="algebra.PolyType.div_struct"></a>

## `div_struct`

<a id="algebra.PolyType.div_num_den"></a>

## `div_num_den`

<a id="algebra.PolyType.DomainLevel"></a>

## `DomainLevel`

<a id="algebra.PolyType.aquire_trait"></a>

## `aquire_trait`

<a id="algebra.PolyType.WrapperFlags"></a>

## `WrapperFlags`

<a id="algebra.PolyType.TraitFlags"></a>

## `TraitFlags`

<a id="algebra.PolyType.BaseList"></a>

## `BaseList`

<a id="algebra.PolyType.*"></a>

## `*`

<a id="algebra.PolyType.*"></a>

## `*`

<a id="algebra.PolyType.*"></a>

## `*`

<a id="algebra.PolyType.TypeFactory"></a>

## `TypeFactory`

<a id="algebra.PolyType.TypeGraph"></a>

## `TypeGraph`

<a id="algebra.PolyType.PolyType"></a>

## `PolyType` Objects

```python
class PolyType(EuclideanCompWrapper)
```

Concrete representation of a Polynomial Ring Extension (R[x]) at Level 4 (POLY).
Why: Manages a composite topological DAG. Acts as a Euclidean domain over a 
specified base ring, enabling multi-variable algebraic geometry computations.

<a id="algebra.PolyType.PolyType.__init__"></a>

#### `__init__`

```python
def __init__(base_d: DomainLevel, coeff_list, var_map, skip_norm=0)
```

<a id="algebra.PolyType.PolyType.__repr__"></a>

#### `__repr__`

```python
def __repr__() -> str
```

Returns the canonical string representation of R[x].

<a id="algebra.PolyType.PolyType.__iter__"></a>

#### `__iter__`

```python
def __iter__()
```

Yields internal sub-nodes for DAG traversal.
Why: Required by the CompWrapper interface to allow the PolyEngine to dynamically 
extract and verify the nested topological BaseList chain.

<a id="algebra.PolyType.PolyType._gen_zero_node_"></a>

#### `_gen_zero_node_`

```python
def _gen_zero_node_()
```

Generates a canonical zero polynomial node sharing the same base domain.

<a id="algebra.PolyType.PolyType._gen_one_node_"></a>

#### `_gen_one_node_`

```python
def _gen_one_node_()
```

Generates a canonical unity polynomial node sharing the same base domain.

<a id="algebra.PolyType.PolyType.__add__"></a>

#### `__add__`

```python
def __add__(other: PolyType) -> PolyType
```

Implements standard merge addition over R[x].

<a id="algebra.PolyType.PolyType.__sub__"></a>

#### `__sub__`

```python
def __sub__(other: PolyType) -> PolyType
```

Implements standard merge subtraction over R[x].

<a id="algebra.PolyType.PolyType.__mul__"></a>

#### `__mul__`

```python
def __mul__(other: PolyType) -> PolyType
```

Implements stream multiplication over R[x].

<a id="algebra.PolyType.PolyType.__neg__"></a>

#### `__neg__`

```python
def __neg__() -> PolyType
```

Computes the exact additive inverse (-R[x]) of the polynomial extension.

<a id="algebra.PolyType.PolyType.__eq__"></a>

#### `__eq__`

```python
def __eq__(other: PolyType) -> bool
```

Verifies strict value equality between two canonical R[x] elements.

<a id="algebra.PolyType.PolyType.__divmod__"></a>

#### `__divmod__`

```python
def __divmod__(other: PolyType) -> tuple[PolyType, PolyType]
```

The primary calculation engine for simultaneous quotient and remainder extraction over R[x].
Why: Evaluates both targets in a single streaming pass to minimize algebraic 
allocation overhead and prevent redundant AST traversals.

<a id="algebra.PolyType.PolyType.__bool__"></a>

#### `__bool__`

```python
def __bool__() -> bool
```

Evaluates to False if the element represents the logical R[x] zero additive identity.

<a id="algebra.PolyType.PolyType.is_one"></a>

#### `is_one`

```python
def is_one() -> bool
```

Returns True iff the polynomial is the constant multiplicative identity 1.

<a id="algebra.PolyType.PolyType.is_unit"></a>

#### `is_unit`

```python
def is_unit() -> bool
```

Returns True iff the polynomial is a constant term whose coefficient is a unit in the base ring.

<a id="algebra.PolyType.PolyType._get_div_struct_"></a>

#### `_get_div_struct_`

```python
def _get_div_struct_() -> div_struct
```

Provides the fractional decomposition blueprint for polynomials used as coefficients.
Why: Enables nested multivariate polynomial reduction to extract common polynomial 
content factors via PolyReduceMultiVar.

<a id="algebra.PolyType.PolyType._get_num_den_"></a>

#### `_get_num_den_`

```python
def _get_num_den_() -> div_num_den
```

Exposes the polynomial itself as the integral numerator with no denominator.

<a id="algebra.PolyType.PolyType.sort_and_combine_terms"></a>

#### `sort_and_combine_terms`

```python
def sort_and_combine_terms() -> None
```

Sorts polynomial terms into canonical descending order and merges like-exponent terms.

<a id="algebra.PolyType.PolyType.align_var_map"></a>

#### `align_var_map`

```python
def align_var_map() -> None
```

Prunes unused variables with zero exponents across all terms and compacts exponent tuples.

<a id="algebra.PolyType.PolyType.normalize"></a>

#### `normalize`

```python
def normalize() -> None
```

Triggers an in-place canonical reduction cascading down to nested sub-components.

<a id="algebra.PolyType.PolyType.promote"></a>

#### `promote`

```python
def promote(d: DomainLevel,
            cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]
```

Escalates the R[x] element up the algebraic coercion tower (e.g., toward higher-dimensional POLY or FRAC).
Delegates routing and instantiation to TypeGraph to maintain decoupling.

<a id="algebra.PolyType.PolyType.fallback"></a>

#### `fallback`

```python
def fallback(cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]
```

Collapses a constant polynomial (zero degree across all variables) down to its base coefficient kernel.
Bypasses redundant allocations by unwrapping the underlying constant wrappernode directly.

<a id="algebra.RatCplxType"></a>

# `RatCplxType`

<a id="algebra.RatCplxType.annotations"></a>

## `annotations`

<a id="algebra.RatCplxType.AlgebraError"></a>

## `AlgebraError`

<a id="algebra.RatCplxType.verify"></a>

## `verify`

<a id="algebra.RatCplxType.AlgebraicWrapper"></a>

## `AlgebraicWrapper`

<a id="algebra.RatCplxType.DivisionWrapper"></a>

## `DivisionWrapper`

<a id="algebra.RatCplxType.DomainLevel"></a>

## `DomainLevel`

<a id="algebra.RatCplxType.WrapperFlags"></a>

## `WrapperFlags`

<a id="algebra.RatCplxType.div_struct"></a>

## `div_struct`

<a id="algebra.RatCplxType.div_num_den"></a>

## `div_num_den`

<a id="algebra.RatCplxType.DivisionRing"></a>

## `DivisionRing`

<a id="algebra.RatCplxType.GaussianInt"></a>

## `GaussianInt`

<a id="algebra.RatCplxType.lcm"></a>

## `lcm`

<a id="algebra.RatCplxType.TypeFactory"></a>

## `TypeFactory`

<a id="algebra.RatCplxType.TypeGraph"></a>

## `TypeGraph`

<a id="algebra.RatCplxType.RatCplxType"></a>

## `RatCplxType` Objects

```python
class RatCplxType(DivisionWrapper)
```

Concrete representation of Gaussian rationals (Q(i)) at Level 3 (CPLX).
Why: Manages a quadratic field extension formed by orthogonal real and imaginary 
rational axes, enforcing the imaginary unit constraint (i^2 = -1).

<a id="algebra.RatCplxType.RatCplxType.__init__"></a>

#### `__init__`

```python
def __init__(Re: DivisionRing, Im: DivisionRing)
```

<a id="algebra.RatCplxType.RatCplxType.__repr__"></a>

#### `__repr__`

```python
def __repr__() -> str
```

Returns the canonical string formatting of the complex number, isolating pure reals when applicable.

<a id="algebra.RatCplxType.RatCplxType.__add__"></a>

#### `__add__`

```python
def __add__(other: RatCplxType) -> RatCplxType
```

Implements component-wise addition over the rational complex extension field.

<a id="algebra.RatCplxType.RatCplxType.__sub__"></a>

#### `__sub__`

```python
def __sub__(other: RatCplxType) -> RatCplxType
```

Implements component-wise subtraction over the rational complex extension field.

<a id="algebra.RatCplxType.RatCplxType.__mul__"></a>

#### `__mul__`

```python
def __mul__(other: RatCplxType) -> RatCplxType
```

Implements exact complex multiplication adhering to the i^2 = -1 constraint.

<a id="algebra.RatCplxType.RatCplxType.__neg__"></a>

#### `__neg__`

```python
def __neg__() -> RatCplxType
```

Computes the unique additive inverse element by negating both real and imaginary parts.

<a id="algebra.RatCplxType.RatCplxType.__eq__"></a>

#### `__eq__`

```python
def __eq__(other: RatCplxType) -> bool
```

Verifies structural and semantic value equality across orthogonal rational axes after canonical normalization.

<a id="algebra.RatCplxType.RatCplxType.__truediv__"></a>

#### `__truediv__`

```python
def __truediv__(other: RatCplxType) -> RatCplxType
```

Executes field-wise exact complex division.
Why: Rationalizes the denominator by multiplying the numerator and denominator 
by the complex conjugate, standardizing projections using the field norm.

<a id="algebra.RatCplxType.RatCplxType.__bool__"></a>

#### `__bool__`

```python
def __bool__() -> bool
```

Evaluates to False only if both the real and imaginary rational parts represent mathematical zeros.

<a id="algebra.RatCplxType.RatCplxType.is_one"></a>

#### `is_one`

```python
def is_one() -> bool
```

<a id="algebra.RatCplxType.RatCplxType.is_unit"></a>

#### `is_unit`

```python
def is_unit() -> bool
```

<a id="algebra.RatCplxType.RatCplxType._get_div_struct_"></a>

#### `_get_div_struct_`

```python
def _get_div_struct_() -> div_struct
```

Get the inner algebraic fractional structure of this ring type,
includes numerator and denominator

<a id="algebra.RatCplxType.RatCplxType._get_num_den_"></a>

#### `_get_num_den_`

```python
def _get_num_den_() -> div_num_den
```

Get the inner algebraic fractional structure of this ring type,
includes numerator and denominator

<a id="algebra.RatCplxType.RatCplxType.normalize"></a>

#### `normalize`

```python
def normalize() -> None
```

Cascades canonical reduction down to the nested rational sub-components.

<a id="algebra.RatCplxType.RatCplxType.promote"></a>

#### `promote`

```python
def promote(d: DomainLevel,
            cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]
```

Escalates the rational complex element up the algebraic coercion tower (e.g., toward polynomials).
Delegates class instantiation to the factory registry to maintain decoupling.

<a id="algebra.RatCplxType.RatCplxType.fallback"></a>

#### `fallback`

```python
def fallback(cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]
```

Collapses the complex element down to a pure rational field element if the imaginary component nullifies.
Bypasses allocations by returning the raw underlying real node directly.

<a id="algebra.RatType"></a>

# `RatType`

<a id="algebra.RatType.annotations"></a>

## `annotations`

<a id="algebra.RatType.AlgebraError"></a>

## `AlgebraError`

<a id="algebra.RatType.verify"></a>

## `verify`

<a id="algebra.RatType.div_struct"></a>

## `div_struct`

<a id="algebra.RatType.div_num_den"></a>

## `div_num_den`

<a id="algebra.RatType.AlgebraicWrapper"></a>

## `AlgebraicWrapper`

<a id="algebra.RatType.DivisionWrapper"></a>

## `DivisionWrapper`

<a id="algebra.RatType.DomainLevel"></a>

## `DomainLevel`

<a id="algebra.RatType.WrapperFlags"></a>

## `WrapperFlags`

<a id="algebra.RatType.mcd"></a>

## `mcd`

<a id="algebra.RatType.lcm"></a>

## `lcm`

<a id="algebra.RatType.TypeFactory"></a>

## `TypeFactory`

<a id="algebra.RatType.TypeGraph"></a>

## `TypeGraph`

<a id="algebra.RatType.RatType"></a>

## `RatType` Objects

```python
class RatType(DivisionWrapper)
```

Concrete representation of rational numbers (Q) at Level 2 (RAT).
Why: Establishes the foundational Field of Fractions. Manages exact division 
by maintaining immutable, coprime arbitrary-precision integer components.

<a id="algebra.RatType.RatType.__init__"></a>

#### `__init__`

```python
def __init__(n: int, d: int)
```

<a id="algebra.RatType.RatType.__repr__"></a>

#### `__repr__`

```python
def __repr__() -> str
```

Returns the canonical fraction string format with standardized negative sign localization.

<a id="algebra.RatType.RatType.__add__"></a>

#### `__add__`

```python
def __add__(other: RatType) -> RatType
```

Implements exact rational addition by finding a common denominator.

<a id="algebra.RatType.RatType.__sub__"></a>

#### `__sub__`

```python
def __sub__(other: RatType) -> RatType
```

Implements exact rational subtraction by finding a common denominator.

<a id="algebra.RatType.RatType.__mul__"></a>

#### `__mul__`

```python
def __mul__(other: RatType) -> RatType
```

Implements exact rational multiplication via component-wise product.

<a id="algebra.RatType.RatType.__neg__"></a>

#### `__neg__`

```python
def __neg__() -> RatType
```

Computes the exact additive inverse (-p/q) of the rational fraction.

<a id="algebra.RatType.RatType.__eq__"></a>

#### `__eq__`

```python
def __eq__(other: RatType) -> bool
```

Verifies semantic value equality.
Why: Enforces canonical normalization on both operands prior to comparison 
to prevent false negatives (e.g., 1/2 vs 2/4).

<a id="algebra.RatType.RatType.__truediv__"></a>

#### `__truediv__`

```python
def __truediv__(other: RatType) -> RatType
```

Executes exact field-wise rational division via reciprocal multiplication.

<a id="algebra.RatType.RatType.__bool__"></a>

#### `__bool__`

```python
def __bool__() -> bool
```

Evaluates to False if the rational element represents the core mathematical zero.

<a id="algebra.RatType.RatType.is_one"></a>

#### `is_one`

```python
def is_one() -> bool
```

<a id="algebra.RatType.RatType.is_unit"></a>

#### `is_unit`

```python
def is_unit() -> bool
```

<a id="algebra.RatType.RatType._get_div_struct_"></a>

#### `_get_div_struct_`

```python
def _get_div_struct_() -> div_struct
```

Get the inner algebraic fractional structure of this ring type,
includes numerator and denominator

<a id="algebra.RatType.RatType._get_num_den_"></a>

#### `_get_num_den_`

```python
def _get_num_den_() -> div_num_den
```

Get the inner algebraic fractional structure of this ring type,
includes numerator and denominator

<a id="algebra.RatType.RatType.normalize"></a>

#### `normalize`

```python
def normalize() -> None
```

Reduces the rational fraction into its canonical form.
Why: Ensures coprime components and a strictly positive denominator via the 
generalized Euclidean algorithm (MCD), preventing integer overflow in deep DAGs.

<a id="algebra.RatType.RatType.promote"></a>

#### `promote`

```python
def promote(d: DomainLevel,
            cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]
```

Escalates the rational element up the algebraic coercion tower.
Delegates object generation to an external factory module to bypass circular loops.

<a id="algebra.RatType.RatType.fallback"></a>

#### `fallback`

```python
def fallback(cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]
```

Demotes the rational number down to a pure integer if the denominator reduces to unity.
Invokes the registry factory lookup to eliminate cross-module circular dependencies.

<a id="algebra.Reduction"></a>

# `Reduction`

<a id="algebra.Reduction.annotations"></a>

## `annotations`

<a id="algebra.Reduction.Tuple"></a>

## `Tuple`

<a id="algebra.Reduction.Callable"></a>

## `Callable`

<a id="algebra.Reduction.AlgebraError"></a>

## `AlgebraError`

<a id="algebra.Reduction.verify"></a>

## `verify`

<a id="algebra.Reduction.DebugLevel"></a>

## `DebugLevel`

<a id="algebra.Reduction.RuntimeConfig"></a>

## `RuntimeConfig`

<a id="algebra.Reduction.PolyMath"></a>

## `PolyMath`

<a id="algebra.Reduction.VarMgr"></a>

## `VarMgr`

<a id="algebra.Reduction.Ring"></a>

## `Ring`

<a id="algebra.Reduction.AlgebraicWrapper"></a>

## `AlgebraicWrapper`

<a id="algebra.Reduction.*"></a>

## `*`

<a id="algebra.Reduction.TraitFlags"></a>

## `TraitFlags`

<a id="algebra.Reduction.WrapperFlags"></a>

## `WrapperFlags`

<a id="algebra.Reduction.mcd"></a>

## `mcd`

<a id="algebra.Reduction.TypeFactory"></a>

## `TypeFactory`

<a id="algebra.Reduction.wrap_up_with_container"></a>

## `wrap_up_with_container`

<a id="algebra.Reduction.BaseList"></a>

## `BaseList`

<a id="algebra.Reduction.IntEnum"></a>

## `IntEnum`

<a id="algebra.Reduction.auto"></a>

## `auto`

<a id="algebra.Reduction.FlagsEnum"></a>

## `FlagsEnum`

<a id="algebra.Reduction.ReductionTarget"></a>

## `ReductionTarget` Objects

```python
class ReductionTarget(IntEnum)
```

<a id="algebra.Reduction.ReductionTarget.ZERO_REMAINDER"></a>

#### `ZERO_REMAINDER`

<a id="algebra.Reduction.ReductionTarget.UNIT_REMAINDER"></a>

#### `UNIT_REMAINDER`

<a id="algebra.Reduction.ReductionType"></a>

## `ReductionType` Objects

```python
class ReductionType(FlagsEnum)
```

<a id="algebra.Reduction.ReductionType.CALC_MCD"></a>

#### `CALC_MCD`

<a id="algebra.Reduction.ReductionType.CALC_LCM"></a>

#### `CALC_LCM`

<a id="algebra.Reduction.ReductionType.CALC_L_REM"></a>

#### `CALC_L_REM`

<a id="algebra.Reduction.ReductionType.CALC_R_REM"></a>

#### `CALC_R_REM`

<a id="algebra.Reduction.ReductionType.CALC_BEZUR_COEFF"></a>

#### `CALC_BEZUR_COEFF`

<a id="algebra.Reduction.reduce_result"></a>

## `reduce_result` Objects

```python
class reduce_result()
```

<a id="algebra.Reduction.reduce_result.__init__"></a>

#### `__init__`

```python
def __init__(flags: ReductionType = 0)
```

<a id="algebra.Reduction.Reduction"></a>

## `Reduction` Objects

```python
class Reduction()
```

Algebraic GCD, LCM, and Bezout coefficient reduction engine for integers,
univariate polynomials, and multivariate polynomials over Euclidean/Division base rings.

<a id="algebra.Reduction.Reduction.Reductor"></a>

## `Reductor` Objects

```python
class Reductor()
```

<a id="algebra.Reduction.Reduction.Reductor.__init__"></a>

#### `__init__`

```python
def __init__(r: AlgebraicWrapper,
             target: ReductionTarget,
             _zero=None,
             _one=None,
             ok: bool = False)
```

<a id="algebra.Reduction.Reduction.Reductor.__divmod__"></a>

#### `__divmod__`

```python
def __divmod__(
    other: Reduction.Reductor
) -> Tuple[Reduction.Reductor, Reduction.Reductor]
```

<a id="algebra.Reduction.Reduction.Reductor.__floordiv__"></a>

#### `__floordiv__`

```python
def __floordiv__(other: Reduction.Reductor) -> Reduction.Reductor
```

Extracts the quotient by explicitly invoking the core __divmod__ contract.

<a id="algebra.Reduction.Reduction.Reductor.__mod__"></a>

#### `__mod__`

```python
def __mod__(other: Reduction.Reductor) -> Reduction.Reductor
```

Extracts the remainder by explicitly invoking the core __divmod__ contract.

<a id="algebra.Reduction.Reduction.IntReductor"></a>

## `IntReductor` Objects

```python
class IntReductor()
```

<a id="algebra.Reduction.Reduction.IntReductor.__init__"></a>

#### `__init__`

```python
def __init__(n: int, target: ReductionTarget, ok: bool = False)
```

<a id="algebra.Reduction.Reduction.IntReductor.__divmod__"></a>

#### `__divmod__`

```python
def __divmod__(
    other: Reduction.IntReductor
) -> Tuple[Reduction.IntReductor, Reduction.IntReductor]
```

<a id="algebra.Reduction.Reduction.IntReductor.__floordiv__"></a>

#### `__floordiv__`

```python
def __floordiv__(other: Reduction.IntReductor) -> Reduction.IntReductor
```

Extracts the quotient by explicitly invoking the core __divmod__ contract.

<a id="algebra.Reduction.Reduction.IntReductor.__mod__"></a>

#### `__mod__`

```python
def __mod__(other: Reduction.IntReductor) -> Reduction.IntReductor
```

Extracts the remainder by explicitly invoking the core __divmod__ contract.

<a id="algebra.Reduction.Reduction._handle_mcd_result_"></a>

#### `_handle_mcd_result_`

```python
@staticmethod
def _handle_mcd_result_(r1, r2, m, result: reduce_result)
```

<a id="algebra.Reduction.Reduction._handle_zero_mcd_result_"></a>

#### `_handle_zero_mcd_result_`

```python
@staticmethod
def _handle_zero_mcd_result_(r1, r2, result: reduce_result) -> bool
```

Short-circuits GCD/LCM reduction when at least one operand is zero,
strictly enforcing gcd(0, 0) == 0 and gcd(0, P) == P.

<a id="algebra.Reduction.Reduction._handle_post_reduction_"></a>

#### `_handle_post_reduction_`

```python
@staticmethod
def _handle_post_reduction_(target: ReductionTarget, b1, b2, r1, r2, m,
                            result: reduce_result, gen_bezur_coeff: Callable)
```

<a id="algebra.Reduction.Reduction.ExecutePolyReduction"></a>

#### `ExecutePolyReduction`

```python
@staticmethod
def ExecutePolyReduction(r1: AlgebraicWrapper, r2: AlgebraicWrapper,
                         result: reduce_result)
```

<a id="algebra.Reduction.Reduction.ExecuteIntReduction"></a>

#### `ExecuteIntReduction`

```python
@staticmethod
def ExecuteIntReduction(n1: int, n2: int, result: reduce_result)
```

<a id="algebra.Reduction.Reduction._extract_coeff_factors_"></a>

#### `_extract_coeff_factors_`

```python
@staticmethod
def _extract_coeff_factors_(r: AlgebraicWrapper,
                            interface,
                            merge_num,
                            merge_den,
                            num_stopped,
                            den_stopped,
                            default_merge_num_func,
                            default_merge_den_func,
                            force_override_default=False)
```

<a id="algebra.Reduction.Reduction._reduce_poly_coeffs_"></a>

#### `_reduce_poly_coeffs_`

```python
@staticmethod
def _reduce_poly_coeffs_(node_list: List[AlgebraicWrapper],
                         default_merge_num_func,
                         default_merge_den_func,
                         force_override_default: bool = False)
```

<a id="algebra.Reduction.Reduction.PolyReduceSingleVar"></a>

#### `PolyReduceSingleVar`

```python
@staticmethod
def PolyReduceSingleVar(r1: AlgebraicWrapper,
                        r2: AlgebraicWrapper,
                        result: reduce_result,
                        is_down_multi_var: bool = False)
```

Computes GCD/LCM and cofactor quotients for univariate polynomials over a division base ring
by extracting content factors and running Euclidean reduction on primitive parts.

<a id="algebra.Reduction.Reduction.PolyReduceSingleVarBaseInt"></a>

#### `PolyReduceSingleVarBaseInt`

```python
@staticmethod
def PolyReduceSingleVarBaseInt(r1: AlgebraicWrapper,
                               r2: AlgebraicWrapper) -> AlgebraicWrapper
```

Computes the GCD of two univariate polynomials over the integer ring Z[x]
by temporarily embedding them into Q[x], invoking PolyReduceSingleVar,
verifying integral closure, and demoting the result back to Z[x].

<a id="algebra.Reduction.Reduction.PolyDemoteNonMainVars"></a>

#### `PolyDemoteNonMainVars`

```python
@staticmethod
def PolyDemoteNonMainVars(
        r1: AlgebraicWrapper, r2: AlgebraicWrapper, base_d: DomainLevel,
        comm_var: str) -> Tuple[AlgebraicWrapper, AlgebraicWrapper]
```

Projects two multivariate polynomials onto the common main variable `comm_var`,
demoting all remaining non-main variables into coefficient polynomials wrapped
in the rational function field (FRAC) to enable univariate Euclidean reduction.

<a id="algebra.Reduction.Reduction.PolyLiftLowerVars"></a>

#### `PolyLiftLowerVars`

```python
@staticmethod
def PolyLiftLowerVars(m: AlgebraicWrapper, base_d: DomainLevel,
                      comm_var: str) -> AlgebraicWrapper
```

Lifts a univariate polynomial over a rational function coefficient domain
back into a flat, canonical multivariate polynomial over `base_d`,
reconstructing the unified variable map and flattened exponent tuples.

<a id="algebra.Reduction.Reduction.PolyReduceMultiVar"></a>

#### `PolyReduceMultiVar`

```python
@staticmethod
def PolyReduceMultiVar(r1: AlgebraicWrapper, r2: AlgebraicWrapper,
                       result: reduce_result)
```

Computes GCD/LCM and cofactor quotients for multivariate polynomials by projecting
onto a common main variable over a rational function field (FRAC) recursively.

<a id="algebra.Ring"></a>

# `Ring`

<a id="algebra.Ring.annotations"></a>

## `annotations`

<a id="algebra.Ring.*"></a>

## `*`

<a id="algebra.Ring.*"></a>

## `*`

<a id="algebra.Ring.RingType"></a>

## `RingType`

<a id="algebra.Ring.AlgebraicWrapper"></a>

## `AlgebraicWrapper`

<a id="algebra.Ring.WrapperFlags"></a>

## `WrapperFlags`

<a id="algebra.Ring.*"></a>

## `*`

<a id="algebra.Ring.NilType"></a>

## `NilType`

<a id="algebra.Ring.special_cache"></a>

## `special_cache`

<a id="algebra.Ring.SpecialCacheStatus"></a>

## `SpecialCacheStatus`

<a id="algebra.Ring.IdentityLRUCache"></a>

## `IdentityLRUCache`

<a id="algebra.Ring.FlagsEnum"></a>

## `FlagsEnum`

<a id="algebra.Ring.RingCheckFlags"></a>

## `RingCheckFlags` Objects

```python
class RingCheckFlags(FlagsEnum)
```

<a id="algebra.Ring.RingCheckFlags.PROMOTE_WITH_TRAIT"></a>

#### `PROMOTE_WITH_TRAIT`

<a id="algebra.Ring.RingCheckFlags.STRICT_ALIGNMENT"></a>

#### `STRICT_ALIGNMENT`

<a id="algebra.Ring.Ring"></a>

## `Ring` Objects

```python
class Ring(RingType)
```

The outer mathematical shell implementing the Pimpl (Pointer to Implementation) idiom.
Why: Acts as a strict type-safety firewall. It isolates the dynamic dispatch and 
topological alignment logic from the raw algebraic kernels, ensuring that all 
binary operations are homomorphically valid before execution.

<a id="algebra.Ring.Ring._TOP_LEVEL_PROMOTE_CACHE"></a>

#### `_TOP_LEVEL_PROMOTE_CACHE`

<a id="algebra.Ring.Ring._CANONICAL_INT_ONE"></a>

#### `_CANONICAL_INT_ONE`

<a id="algebra.Ring.Ring._get_canonical_int_one_"></a>

#### `_get_canonical_int_one_`

```python
@classmethod
def _get_canonical_int_one_(cls) -> AlgebraicWrapper
```

Returns the globally shared, immutable IntType(1) base kernel.
Guarantees the UNFALLBACK lifecycle flag is permanently stripped on cold start.

<a id="algebra.Ring.Ring.__init__"></a>

#### `__init__`

```python
def __init__(node: AlgebraicWrapper = NilType(),
             d: DomainLevel = DomainLevel.NIL,
             **kargs)
```

<a id="algebra.Ring.Ring.__repr__"></a>

#### `__repr__`

```python
def __repr__() -> str
```

<a id="algebra.Ring.Ring.__add__"></a>

#### `__add__`

```python
def __add__(other: Ring) -> Ring
```

Executes homomorphic ring addition.
Why: Intercepts the operation to enforce topological alignment (promotion) between 
operands. Post-calculation, it triggers a maximal collapse (fallback) to reclaim 
memory and maintain the lowest possible structural complexity.

<a id="algebra.Ring.Ring.__sub__"></a>

#### `__sub__`

```python
def __sub__(other: Ring) -> Ring
```

Executes homomorphic ring subtraction.
Why: Mirrors the addition pipeline, ensuring strict domain boundaries and 
triggering O(1) identity shortcuts when interacting with Nil annihilators.

<a id="algebra.Ring.Ring.__mul__"></a>

#### `__mul__`

```python
def __mul__(other: Ring) -> Ring
```

Executes homomorphic ring multiplication.
Why: Aligns calculation layers and short-circuits zero annihilation instantly, 
preventing deep AST traversals when multiplying by a logical zero.

<a id="algebra.Ring.Ring.__neg__"></a>

#### `__neg__`

```python
def __neg__() -> Ring
```

Delegates additive inversion to the active payload element.
Why: Enforces directional trait constraints via the polymorphic dispatch slot 
before allowing the unary transformation to mutate the inner kernel.

<a id="algebra.Ring.Ring.__eq__"></a>

#### `__eq__`

```python
def __eq__(other: Ring) -> bool
```

Verifies strict mathematical equality between two ring elements.
Why: Forces both operands into their maximally collapsed, canonical forms 
before performing a structural comparison, preventing false negatives caused 
by unreduced fractions or unnormalized polynomials.

<a id="algebra.Ring.Ring.__bool__"></a>

#### `__bool__`

```python
def __bool__() -> bool
```

Proxies truthiness directly down to the internal wrapped mathematical element.

<a id="algebra.Ring.Ring._get_div_struct_"></a>

#### `_get_div_struct_`

```python
def _get_div_struct_() -> div_struct
```

Retrieves the fractional decomposition descriptor (numerator/denominator builders and combinators)
for the underlying algebraic domain, promoting the inner node to the shell&#x27;s target level first.

<a id="algebra.Ring.Ring._get_num_den_"></a>

#### `_get_num_den_`

```python
def _get_num_den_() -> div_num_den
```

Extracts the canonical numerator and denominator components from the promoted inner kernel
to support content extraction and GCD reduction across nested polynomial rings.

<a id="algebra.Ring.Ring.is_unit"></a>

#### `is_unit`

```python
def is_unit() -> bool
```

Delegates multiplicative unit verification (invertibility in the base ring) to the inner kernel.

<a id="algebra.Ring.Ring.zero"></a>

#### `zero`

```python
def zero() -> Ring
```

Constructs the canonical additive identity element (0) wrapped inside a matching Ring shell.
Preserves the current domain boundary and topological `BaseList` chain.

<a id="algebra.Ring.Ring.one"></a>

#### `one`

```python
def one() -> Ring
```

Constructs the canonical multiplicative identity element (1) wrapped inside a matching Ring shell.
Binds the globally shared canonical integer unity singleton when no custom kernel unity is defined.

<a id="algebra.Ring.Ring.is_one"></a>

#### `is_one`

```python
def is_one() -> bool
```

Evaluates whether the wrapped algebraic element is strictly equal to multiplicative unity (1).
Delegates directly to the inner maximally collapsed `wrappernode`.

<a id="algebra.Ring.Ring._gen_ring_"></a>

#### `_gen_ring_`

```python
def _gen_ring_(node: AlgebraicWrapper = NilType(),
               d: DomainLevel = DomainLevel.NIL,
               cache: special_cache = None) -> Ring
```

Virtual factory method to instantiate a new Ring container with explicit domain constraints.

<a id="algebra.Ring.Ring._init_cache_"></a>

#### `_init_cache_`

```python
def _init_cache_() -> special_cache
```

<a id="algebra.Ring.Ring._init_promote_cache_"></a>

#### `_init_promote_cache_`

```python
def _init_promote_cache_() -> special_cache
```

<a id="algebra.Ring.Ring._fill_cache_with_full_chain_"></a>

#### `_fill_cache_with_full_chain_`

```python
def _fill_cache_with_full_chain_() -> special_cache
```

<a id="algebra.Ring.Ring._init_comcache_for_unary_op_"></a>

#### `_init_comcache_for_unary_op_`

```python
def _init_comcache_for_unary_op_() -> special_cache
```

<a id="algebra.Ring.Ring._pre_check_promote_"></a>

#### `_pre_check_promote_`

```python
def _pre_check_promote_(
    other: Ring, chkflags: RingCheckFlags
) -> tuple[special_cache, special_cache, special_cache, DomainLevel]
```

Calculates the Least Upper Bound (LUB / join) domain in the coercion lattice for upward promotion.

<a id="algebra.Ring.Ring._specified_check_"></a>

#### `_specified_check_`

```python
def _specified_check_(other: Ring) -> bool
```

Defensive capability verification slot; acts as a standard passthrough hook for the base Ring.

<a id="algebra.Ring.Ring.promote_to_top_level"></a>

#### `promote_to_top_level`

```python
def promote_to_top_level() -> AlgebraicWrapper
```

Escalates the inner wrapper to its maximum domain level with identity-cached acceleration.

<a id="algebra.Ring.Ring._check_and_promote_"></a>

#### `_check_and_promote_`

```python
@staticmethod
def _check_and_promote_(
    r1: Ring,
    r2: Ring,
    chkflags: RingCheckFlags = 0
) -> tuple[AlgebraicWrapper, AlgebraicWrapper, special_cache]
```

Analyzes domain levels and promotes the lower operand to match the higher topological level.
Why: Guarantees that binary operations only occur between structurally isomorphic 
kernels. Conditionally applies O(1) algebraic trait verification to bypass 
expensive lookup tables for standard operations.

<a id="algebra.Ring.Ring._transfer_domain_level_"></a>

#### `_transfer_domain_level_`

```python
def _transfer_domain_level_(d: DomainLevel) -> Ring
```

Forcibly morphs the outer safety domain boundary if the inner node complies with the target constraints.
Why: Re-evaluates the resulting core node&#x27;s capabilities to preserve specialized 
structural traits (e.g., Euclidean) upon re-wrapping via the RingUtils factory.

<a id="algebra.Ring.Ring._get_real_level_"></a>

#### `_get_real_level_`

```python
def _get_real_level_() -> DomainLevel
```

Unwraps the internal expression element to evaluate its exact simplified mathematical domain.

<a id="algebra.Ring.Ring._can_transfer_to_level_"></a>

#### `_can_transfer_to_level_`

```python
def _can_transfer_to_level_(d: DomainLevel) -> bool
```

Queries whether the inner simplified entity can legally reside within a specified domain boundary.

<a id="algebra.RingEx"></a>

# `RingEx`

<a id="algebra.RingEx.annotations"></a>

## `annotations`

<a id="algebra.RingEx.AlgebraError"></a>

## `AlgebraError`

<a id="algebra.RingEx.verify"></a>

## `verify`

<a id="algebra.RingEx.RuntimeConfig"></a>

## `RuntimeConfig`

<a id="algebra.RingEx.DebugLevel"></a>

## `DebugLevel`

<a id="algebra.RingEx.EuclideanTrait"></a>

## `EuclideanTrait`

<a id="algebra.RingEx.DivisionTrait"></a>

## `DivisionTrait`

<a id="algebra.RingEx.Ring"></a>

## `Ring`

<a id="algebra.RingEx.RingCheckFlags"></a>

## `RingCheckFlags`

<a id="algebra.RingEx.DomainLevel"></a>

## `DomainLevel`

<a id="algebra.RingEx.get_trait_with_domain"></a>

## `get_trait_with_domain`

<a id="algebra.RingEx.AlgebraicWrapper"></a>

## `AlgebraicWrapper`

<a id="algebra.RingEx.TraitFlags"></a>

## `TraitFlags`

<a id="algebra.RingEx.NilType"></a>

## `NilType`

<a id="algebra.RingEx.special_cache"></a>

## `special_cache`

<a id="algebra.RingEx.SpecialCacheStatus"></a>

## `SpecialCacheStatus`

<a id="algebra.RingEx.BaseList"></a>

## `BaseList`

<a id="algebra.RingEx.copy"></a>

## `copy`

<a id="algebra.RingEx.EuclideanRing"></a>

## `EuclideanRing` Objects

```python
class EuclideanRing(Ring, EuclideanTrait)
```

A specialized algebraic shell enforcing Euclidean domain behaviors.
Why: Guarantees the existence of a well-defined division-with-remainder mechanism 
via a valuation function, rejecting incompatible operands at the type level.

<a id="algebra.RingEx.EuclideanRing.__init__"></a>

#### `__init__`

```python
def __init__(node: AlgebraicWrapper, d: DomainLevel, **kargs)
```

<a id="algebra.RingEx.EuclideanRing.__divmod__"></a>

#### `__divmod__`

```python
def __divmod__(other: EuclideanRing) -> tuple[EuclideanRing, EuclideanRing]
```

The primary calculation engine for simultaneous quotient and remainder extraction.
Why: Evaluates both targets in a single operation to minimize pipeline allocation 
overhead and prevent redundant AST traversals.

<a id="algebra.RingEx.EuclideanRing._specified_check_"></a>

#### `_specified_check_`

```python
def _specified_check_(other: EuclideanRing) -> bool
```

Polymorphicly overrides the base contract to enforce operational constraints on Euclidean elements.

<a id="algebra.RingEx.EuclideanRing._gen_ring_"></a>

#### `_gen_ring_`

```python
def _gen_ring_(node: AlgebraicWrapper = NilType(),
               d: DomainLevel = DomainLevel.NIL,
               cache: special_cache = None) -> Ring
```

Virtual factory method overriding the base Ring constructor to preserve Euclidean trait constraints.

<a id="algebra.RingEx.DivisionRing"></a>

## `DivisionRing` Objects

```python
class DivisionRing(Ring, DivisionTrait)
```

A specialized algebraic shell enforcing field-wise division traits.
Why: Provides the core container logic for algebraic field extensions (e.g., Rationals), 
ensuring every non-zero element possesses a multiplicative inverse.

<a id="algebra.RingEx.DivisionRing.__init__"></a>

#### `__init__`

```python
def __init__(node: AlgebraicWrapper, d: DomainLevel, **kargs)
```

<a id="algebra.RingEx.DivisionRing.__truediv__"></a>

#### `__truediv__`

```python
def __truediv__(other: DivisionRing) -> DivisionRing
```

Executes exact field-wise division by multiplying with the inverse of the denominator.
Why: Explicitly requests trait promotion to align operands within a valid division 
ring or field before executing the kernel operation.

<a id="algebra.RingEx.DivisionRing._specified_check_"></a>

#### `_specified_check_`

```python
def _specified_check_(other: DivisionRing) -> bool
```

Polymorphicly overrides the base contract to enforce operational constraints on division ring elements.

<a id="algebra.RingEx.DivisionRing._gen_ring_"></a>

#### `_gen_ring_`

```python
def _gen_ring_(node: AlgebraicWrapper = NilType(),
               d: DomainLevel = DomainLevel.NIL,
               cache: special_cache = None) -> Ring
```

Virtual factory method overriding the base Ring constructor to preserve division ring trait constraints.

<a id="algebra.RingEx.CompRing"></a>

## `CompRing` Objects

```python
class CompRing(Ring)
```

A specialized algebraic shell tracking elements that exhibit a composite structural topology.
Why: Maintains multi-variable and multi-component algebraic boundaries (BaseList) 
down the coercion tower, ensuring topological integrity during deep AST evaluation.

<a id="algebra.RingEx.CompRing.__init__"></a>

#### `__init__`

```python
def __init__(node: AlgebraicWrapper,
             d: DomainLevel,
             base_d: DomainLevel = DomainLevel.NIL,
             bases=None,
             **kargs)
```

<a id="algebra.RingEx.CompRing.__repr__"></a>

#### `__repr__`

```python
def __repr__() -> str
```

<a id="algebra.RingEx.CompRing.__iter__"></a>

#### `__iter__`

```python
def __iter__()
```

<a id="algebra.RingEx.CompRing._specified_check_"></a>

#### `_specified_check_`

```python
def _specified_check_(other: CompRing) -> bool
```

Polymorphicly overrides the base contract to enforce operational constraints on composite elements.

<a id="algebra.RingEx.CompRing._gen_ring_"></a>

#### `_gen_ring_`

```python
def _gen_ring_(node: AlgebraicWrapper = NilType(),
               d: DomainLevel = DomainLevel.NIL,
               cache: special_cache = None) -> Ring
```

Virtual factory method overriding the base Ring constructor to preserve composite ring trait constraints.

<a id="algebra.RingEx.CompRing._init_cache_"></a>

#### `_init_cache_`

```python
def _init_cache_() -> special_cache
```

<a id="algebra.RingEx.CompRing._init_promote_cache_"></a>

#### `_init_promote_cache_`

```python
def _init_promote_cache_() -> special_cache
```

<a id="algebra.RingEx.CompRing._fill_cache_with_full_chain_"></a>

#### `_fill_cache_with_full_chain_`

```python
def _fill_cache_with_full_chain_() -> special_cache
```

<a id="algebra.RingEx.CompRing._init_comcache_for_unary_op_"></a>

#### `_init_comcache_for_unary_op_`

```python
def _init_comcache_for_unary_op_() -> special_cache
```

<a id="algebra.RingEx.CompRing._pre_check_promote_"></a>

#### `_pre_check_promote_`

```python
def _pre_check_promote_(
    other: Ring, chkflags: RingCheckFlags
) -> tuple[special_cache, special_cache, special_cache, DomainLevel]
```

Executes a topological zip operation to align multi-variable base chains.
Why: Prevents dimension mismatch (e.g., adding a polynomial in &#x27;x&#x27; to a polynomial in &#x27;y&#x27;) 
by verifying the structural isomorphism of both operands&#x27; BaseLists.

<a id="algebra.RingEx.CompRing._transfer_domain_level_"></a>

#### `_transfer_domain_level_`

```python
def _transfer_domain_level_(d: DomainLevel) -> Ring
```

Forcibly morphs the outer safety domain boundary if the inner node complies with the target level constraints.
Re-evaluates the resulting core node&#x27;s capabilities to preserve specialized structural traits upon re-wrapping.

<a id="algebra.RingEx.CompRing._can_transfer_to_level_"></a>

#### `_can_transfer_to_level_`

```python
def _can_transfer_to_level_(d: DomainLevel) -> bool
```

Queries whether the inner simplified entity can legally reside within a specified domain boundary.

<a id="algebra.RingEx.EuclideanCompRing"></a>

## `EuclideanCompRing` Objects

```python
class EuclideanCompRing(EuclideanRing, CompRing)
```

A specialized algebraic shell hybridizing Euclidean domain behaviors with a composite topology.
Why: Utilizes C3 Method Resolution Order (MRO) to act as the primary type-safety 
container for high-level polynomial ring elements (POLY).

<a id="algebra.RingEx.EuclideanCompRing.__init__"></a>

#### `__init__`

```python
def __init__(node: AlgebraicWrapper, d: DomainLevel, **kargs)
```

<a id="algebra.RingEx.EuclideanCompRing._specified_check_"></a>

#### `_specified_check_`

```python
def _specified_check_(other: EuclideanCompRing) -> bool
```

Cascades capability verification down the MRO chain to validate joint Euclidean and composite properties.

<a id="algebra.RingEx.EuclideanCompRing._gen_ring_"></a>

#### `_gen_ring_`

```python
def _gen_ring_(node: AlgebraicWrapper = NilType(),
               d: DomainLevel = DomainLevel.NIL,
               cache: special_cache = None) -> Ring
```

Virtual factory method overriding the base Ring constructor to preserve Euclidean composite traits.

<a id="algebra.RingEx.DivisionCompRing"></a>

## `DivisionCompRing` Objects

```python
class DivisionCompRing(DivisionRing, CompRing)
```

A specialized algebraic shell hybridizing field-wise division traits with a composite topology.
Why: Utilizes C3 MRO to act as the primary type-safety container for high-level 
rational function fraction elements (FRAC).

<a id="algebra.RingEx.DivisionCompRing.__init__"></a>

#### `__init__`

```python
def __init__(node: AlgebraicWrapper, d: DomainLevel, **kargs)
```

<a id="algebra.RingEx.DivisionCompRing._specified_check_"></a>

#### `_specified_check_`

```python
def _specified_check_(other: DivisionCompRing) -> bool
```

Cascades capability verification down the MRO chain to validate joint division and composite properties.

<a id="algebra.RingEx.DivisionCompRing._gen_ring_"></a>

#### `_gen_ring_`

```python
def _gen_ring_(node: AlgebraicWrapper = NilType(),
               d: DomainLevel = DomainLevel.NIL,
               cache: special_cache = None) -> Ring
```

Virtual factory method overriding the base Ring constructor to preserve division composite traits.

<a id="algebra.RingType"></a>

# `RingType`

<a id="algebra.RingType.annotations"></a>

## `annotations`

<a id="algebra.RingType.ABC"></a>

## `ABC`

<a id="algebra.RingType.abstractmethod"></a>

## `abstractmethod`

<a id="algebra.RingType.div_struct"></a>

## `div_struct` Objects

```python
class div_struct()
```

Blueprint descriptor encapsulating factory callbacks and reduction combinators
for decomposing ring coefficients into fractional numerator/denominator pairs.
Why: Decouples multivariate polynomial GCD content extraction from concrete coefficient types.

<a id="algebra.RingType.div_struct.__init__"></a>

#### `__init__`

```python
def __init__(cb=None,
             cb_num_comb=None,
             cb_den_comb=None,
             ref_one_num=None,
             ref_one_den=None)
```

<a id="algebra.RingType.div_num_den"></a>

## `div_num_den` Objects

```python
class div_num_den()
```

Container pairing the extracted integral numerator and denominator components
of an algebraic element for content reduction.

<a id="algebra.RingType.div_num_den.__init__"></a>

#### `__init__`

```python
def __init__(num=None, den=None)
```

<a id="algebra.RingType.CriticalElementIntf"></a>

## `CriticalElementIntf` Objects

```python
class CriticalElementIntf(ABC)
```

Abstract interface defining identity element generators and predicates for algebraic structures.
Why: Standardizes access to additive (0) and multiplicative (1) identities across 
both raw kernels and polymorphic Ring shells without hardcoding concrete types.

<a id="algebra.RingType.CriticalElementIntf.zero"></a>

#### `zero`

```python
@abstractmethod
def zero() -> RingType
```

Constructs and returns the canonical additive identity element (0) within the current algebraic domain.

<a id="algebra.RingType.CriticalElementIntf.one"></a>

#### `one`

```python
@abstractmethod
def one() -> RingType
```

Constructs and returns the canonical multiplicative identity element (1) within the current algebraic domain.

<a id="algebra.RingType.CriticalElementIntf.is_one"></a>

#### `is_one`

```python
@abstractmethod
def is_one() -> bool
```

Evaluates whether this element is strictly equal to the multiplicative identity (1) of its domain.

<a id="algebra.RingType.ReductionIntf"></a>

## `ReductionIntf` Objects

```python
class ReductionIntf(ABC)
```

Abstract interface exposing algebraic invertibility and fractional decomposition hooks.
Why: Enables generic GCD, LCM, and primitive-part reduction algorithms to extract 
common content factors uniformly across Z, Q, Q(i), R[x], and R(x).

<a id="algebra.RingType.ReductionIntf.is_unit"></a>

#### `is_unit`

```python
@abstractmethod
def is_unit() -> bool
```

Evaluates whether this element is a multiplicative unit (possesses a multiplicative inverse within its ring).

<a id="algebra.RingType.ReductionIntf._get_div_struct_"></a>

#### `_get_div_struct_`

```python
@abstractmethod
def _get_div_struct_() -> div_struct
```

Retrieves the fractional decomposition blueprint for this ring type,
providing constructor callbacks and GCD/LCM combinators for numerators and denominators.

<a id="algebra.RingType.ReductionIntf._get_num_den_"></a>

#### `_get_num_den_`

```python
@abstractmethod
def _get_num_den_() -> div_num_den
```

Decomposes this element into an integral numerator and denominator pair (`div_num_den`)
for content extraction during polynomial reduction.

<a id="algebra.RingType.RingType"></a>

## `RingType` Objects

```python
class RingType(CriticalElementIntf, ReductionIntf)
```

The root mathematical interface establishing abstract ring axioms.
Why: Mandates the strict structural contracts required for valid algebraic operations, 
ensuring all derived kernels adhere to homomorphic evaluation rules.

<a id="algebra.RingType.RingType.__init__"></a>

#### `__init__`

```python
def __init__()
```

<a id="algebra.RingType.RingType.__add__"></a>

#### `__add__`

```python
@abstractmethod
def __add__(other: RingType) -> RingType
```

Executes exact ring addition, preserving topological alignment.

<a id="algebra.RingType.RingType.__sub__"></a>

#### `__sub__`

```python
@abstractmethod
def __sub__(other: RingType) -> RingType
```

Executes exact ring subtraction via the additive inverse.

<a id="algebra.RingType.RingType.__mul__"></a>

#### `__mul__`

```python
@abstractmethod
def __mul__(other: RingType) -> RingType
```

Executes exact ring multiplication across the algebraic domain.

<a id="algebra.RingType.RingType.__neg__"></a>

#### `__neg__`

```python
@abstractmethod
def __neg__() -> RingType
```

Computes the unique additive inverse element such that a + (-a) = 0.

<a id="algebra.RingType.RingType.__eq__"></a>

#### `__eq__`

```python
@abstractmethod
def __eq__(other: RingType) -> bool
```

Verifies strict mathematical equality between two ring elements.
Why: Requires both operands to occupy the identical topological domain and 
represent semantically identical values post-canonical reduction.

<a id="algebra.RingType.RingType.__bool__"></a>

#### `__bool__`

```python
def __bool__() -> bool
```

Evaluates the non-triviality of the element.
Returns False strictly if the element is a verified mathematical zero or the Nil annihilator.

<a id="algebra.RingType.RingType.zero"></a>

#### `zero`

```python
def zero() -> RingType
```

Default fallback returning None to signal that the outer Ring shell should bind the universal Nil annihilator.

<a id="algebra.RingType.RingType.one"></a>

#### `one`

```python
def one() -> RingType
```

Default fallback returning None to signal that the outer Ring shell should bind canonical integer unity (1).

<a id="algebra.RingType.RingType.is_one"></a>

#### `is_one`

```python
def is_one() -> bool
```

Default predicate returning False unless overridden by a domain-specific unity check.

<a id="algebra.RingType.RingType.is_unit"></a>

#### `is_unit`

```python
def is_unit() -> bool
```

Default predicate returning False unless overridden by a domain-specific unit check.

<a id="algebra.RingType.RingType._get_div_struct_"></a>

#### `_get_div_struct_`

```python
def _get_div_struct_() -> div_struct
```

Default hook returning None for domains that do not support fractional content decomposition.

<a id="algebra.RingType.RingType._get_num_den_"></a>

#### `_get_num_den_`

```python
def _get_num_den_()
```

Default hook returning None when no numerator/denominator decomposition is defined.

<a id="algebra.RingType.DivisionTrait"></a>

## `DivisionTrait` Objects

```python
class DivisionTrait(ABC)
```

An independent root trait enabling precise algebraic field division (/).
Why: Segregates field-specific axioms from general rings, guaranteeing that 
components can safely undergo evaluation of multiplicative inverses.

<a id="algebra.RingType.DivisionTrait.__truediv__"></a>

#### `__truediv__`

```python
@abstractmethod
def __truediv__(other: DivisionTrait) -> DivisionTrait
```

Executes exact field division.
Contract: Must raise an AlgebraError if the denominator evaluates to a mathematical zero.

<a id="algebra.RingType.EuclideanTrait"></a>

## `EuclideanTrait` Objects

```python
class EuclideanTrait(ABC)
```

An independent root trait enabling algorithmic division with remainder.
Why: Establishes the base contract for Euclidean domains (e.g., Integers, Polynomials), 
providing default routing for floor division and modulo operations.

<a id="algebra.RingType.EuclideanTrait.__divmod__"></a>

#### `__divmod__`

```python
@abstractmethod
def __divmod__(other: EuclideanTrait) -> tuple[EuclideanTrait, EuclideanTrait]
```

The primary calculation engine for simultaneous quotient and remainder extraction.
Why: Evaluates both targets in a single passive loop to minimize pipeline 
allocation weight and prevent redundant AST traversals.

<a id="algebra.RingType.EuclideanTrait.__floordiv__"></a>

#### `__floordiv__`

```python
def __floordiv__(other: EuclideanTrait) -> EuclideanTrait
```

Extracts the quotient by explicitly invoking the core __divmod__ contract.

<a id="algebra.RingType.EuclideanTrait.__mod__"></a>

#### `__mod__`

```python
def __mod__(other: EuclideanTrait) -> EuclideanTrait
```

Extracts the remainder by explicitly invoking the core __divmod__ contract.

<a id="algebra.RingUtils"></a>

# `RingUtils`

<a id="algebra.RingUtils.annotations"></a>

## `annotations`

<a id="algebra.RingUtils._wrap_up_with_container_"></a>

#### `_wrap_up_with_container_`

```python
def _wrap_up_with_container_(node, d: DomainLevel, *args, **kargs) -> Ring
```

Finalizes the algebraic pipeline by encapsulating a raw kernel node inside its appropriate container shell.
Why: Acts as the Type Erasure boundary. It queries O(1) static domain capability vtables 
to resolve joint trait and composite structural constraints, dynamically instantiating 
the correct polymorphic shell without exposing kernel details to the caller.

<a id="algebra.RingUtils.wrap_up_with_container"></a>

#### `wrap_up_with_container`

```python
def wrap_up_with_container(node, d: DomainLevel, *args, **kargs) -> Ring
```

Public container-wrapping entry point that optionally executes maximal structural collapse (fallback)
before sealing the raw kernel inside its polymorphic Ring shell.
Invariant: When `do_fallback=True`, guarantees the resulting shell strictly holds a maximally 
collapsed wrappernode with the `UNFALLBACK` flag cleared.

<a id="algebra.SpecialCache"></a>

# `SpecialCache`

<a id="algebra.SpecialCache.annotations"></a>

## `annotations`

<a id="algebra.SpecialCache.BaseList"></a>

## `BaseList`

<a id="algebra.SpecialCache.FlagsEnum"></a>

## `FlagsEnum`

<a id="algebra.SpecialCache.auto"></a>

## `auto`

<a id="algebra.SpecialCache.SpecialCacheStatus"></a>

## `SpecialCacheStatus` Objects

```python
class SpecialCacheStatus(FlagsEnum)
```

<a id="algebra.SpecialCache.SpecialCacheStatus.ALGEBRA_OBJ_NOT_STRICTLY_ALIGNED"></a>

#### `ALGEBRA_OBJ_NOT_STRICTLY_ALIGNED`

<a id="algebra.SpecialCache.special_cache"></a>

## `special_cache` Objects

```python
class special_cache()
```

A transient context object passed through the promotion and fallback pipelines.
Why: Carries topological metadata (BaseList) across the Type Erasure boundary, 
allowing raw kernels to reconstruct their multi-variable dimensions during coercion.

<a id="algebra.SpecialCache.special_cache.__init__"></a>

#### `__init__`

```python
def __init__(bases=None, ok=False)
```

<a id="algebra.SpecialCache.special_cache.__bool__"></a>

#### `__bool__`

```python
def __bool__()
```

Evaluates to False if the cache has successfully resolved its topological routing.

<a id="algebra.SpecialCache.special_cache.link"></a>

#### `link`

```python
def link(other: special_cache)
```

Fuses two topological cache contexts.
Why: Employs the BaseList.hinge mechanism to safely concatenate dimensional 
chains without triggering aliasing mutations in the shared DAG.

<a id="algebra.TraitFlags"></a>

# `TraitFlags`

<a id="algebra.TraitFlags.auto"></a>

## `auto`

<a id="algebra.TraitFlags.FlagsEnum"></a>

## `FlagsEnum`

<a id="algebra.TraitFlags.TraitFlags"></a>

## `TraitFlags` Objects

```python
class TraitFlags(FlagsEnum)
```

Orthogonal mathematical trait bitmasks representing algebraic capabilities of a domain.
Why: Enables O(1) runtime dispatch and contract verification based on abstract 
algebraic structures (e.g., Fields vs. Euclidean domains) without RTTI overhead.

<a id="algebra.TraitFlags.TraitFlags.EUCLIDEAN"></a>

#### `EUCLIDEAN`

<a id="algebra.TraitFlags.TraitFlags.DIVISION"></a>

#### `DIVISION`

<a id="algebra.TraitFlags.TraitFlags.COMPOSITE"></a>

#### `COMPOSITE`

<a id="algebra.TypeFactory"></a>

# `TypeFactory`

<a id="algebra.TypeFactory.annotations"></a>

## `annotations`

<a id="algebra.TypeFactory.TYPE_CHECKING"></a>

## `TYPE_CHECKING`

<a id="algebra.TypeFactory.importlib"></a>

## `importlib`

<a id="algebra.TypeFactory.DomainLevel"></a>

## `DomainLevel`

<a id="algebra.TypeFactory.MAX_DOMAIN_LEVEL"></a>

## `MAX_DOMAIN_LEVEL`

<a id="algebra.TypeFactory.TypeFactory"></a>

## `TypeFactory` Objects

```python
class TypeFactory()
```

High-performance class factory utilizing a lazy-loading Virtual Page Fault mechanism.
Why: Maintains a flat Look-up Table (LUT) to store meta-class constructors. This 
achieves O(1) instantiation performance while completely eliminating Circular Dependency 
deadlocks during Python&#x27;s module initialization phase.

[C++ Migration Note]: In a multi-threaded C++ environment, the _LUT array must be 
populated using std::call_once or atomic Compare-and-Swap (CAS) to ensure thread-safe 
lazy initialization without locking overhead.

<a id="algebra.TypeFactory.TypeFactory.register"></a>

#### `register`

```python
@classmethod
def register(cls, domain: DomainLevel, target_class)
```

Mounts a concrete AlgebraicWrapper class pointer onto its designated vtable slot.
Why: Allows concrete modules to self-register upon load, adhering to the 
Open-Closed Principle (OCP).

<a id="algebra.TypeFactory.TypeFactory.create"></a>

#### `create`

```python
@classmethod
def create(cls, domain: DomainLevel, *args, **kwargs)
```

Resolves and instantiates an algebraic element at a specified tower tier.
Why: Intercepts null vtable entries to dynamically link (dlopen) hidden modules 
on demand, acting as a software-level Page Fault handler.

<a id="algebra.TypeGraph"></a>

# `TypeGraph`

<a id="algebra.TypeGraph.Callable"></a>

## `Callable`

<a id="algebra.TypeGraph.Optional"></a>

## `Optional`

<a id="algebra.TypeGraph.List"></a>

## `List`

<a id="algebra.TypeGraph.Tuple"></a>

## `Tuple`

<a id="algebra.TypeGraph.AlgebraError"></a>

## `AlgebraError`

<a id="algebra.TypeGraph.verify"></a>

## `verify`

<a id="algebra.TypeGraph.WarningLevel"></a>

## `WarningLevel`

<a id="algebra.TypeGraph.TRACE_LOG"></a>

## `TRACE_LOG`

<a id="algebra.TypeGraph.DebugLevel"></a>

## `DebugLevel`

<a id="algebra.TypeGraph.RuntimeConfig"></a>

## `RuntimeConfig`

<a id="algebra.TypeGraph.DomainLevel"></a>

## `DomainLevel`

<a id="algebra.TypeGraph.MAX_DOMAIN_LEVEL"></a>

## `MAX_DOMAIN_LEVEL`

<a id="algebra.TypeGraph.AlgebraicWrapper"></a>

## `AlgebraicWrapper`

<a id="algebra.TypeGraph.WrapperFlags"></a>

## `WrapperFlags`

<a id="algebra.TypeGraph.wrap_up_with_container"></a>

## `wrap_up_with_container`

<a id="algebra.TypeGraph.special_cache"></a>

## `special_cache`

<a id="algebra.TypeGraph.BaseList"></a>

## `BaseList`

<a id="algebra.TypeGraph.TraitFlags"></a>

## `TraitFlags`

<a id="algebra.TypeGraph.VerifyAlgebraTree"></a>

## `VerifyAlgebraTree`

<a id="algebra.TypeGraph.PromoteFunc"></a>

#### `PromoteFunc`

<a id="algebra.TypeGraph.FallbackFunc"></a>

#### `FallbackFunc`

<a id="algebra.TypeGraph.default_promote"></a>

#### `default_promote`

```python
def default_promote(
        node: AlgebraicWrapper, d: DomainLevel,
        cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]
```

Default NOP (No-Operation) routing stub for unmapped promotion edges.

<a id="algebra.TypeGraph.default_fallback"></a>

#### `default_fallback`

```python
def default_fallback(
        node: AlgebraicWrapper,
        cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]
```

Default NOP (No-Operation) routing stub for unmapped fallback edges.

<a id="algebra.TypeGraph.TypeGraph"></a>

## `TypeGraph` Objects

```python
class TypeGraph()
```

High-performance Directed Acyclic Graph (DAG) orchestrating algebraic type coercions.

Implements a deterministic finite state machine via an O(1) Adjacency Matrix.
Why: This architecture completely bypasses polymorphic vtable overhead and deep 
recursive call stacks, providing a flat, data-driven routing topology that is 
highly optimized for future C++ compile-time resolution (constexpr arrays).

<a id="algebra.TypeGraph.TypeGraph._initialized"></a>

#### `_initialized`

<a id="algebra.TypeGraph.TypeGraph.initialize"></a>

#### `initialize`

```python
@classmethod
def initialize(cls) -> None
```

Bootstraps the adjacency matrices with safe NOP stubs.
Must be invoked strictly once during system startup to prevent race conditions.

<a id="algebra.TypeGraph.TypeGraph.register_promote_route"></a>

#### `register_promote_route`

```python
@classmethod
def register_promote_route(cls, src: DomainLevel, dst: DomainLevel,
                           func: PromoteFunc) -> None
```

Injects a directed edge into the promotion DAG.

@param src: The origin DomainLevel.
@param dst: The target DomainLevel.
@param func: The coercion functor executing the structural escalation.

<a id="algebra.TypeGraph.TypeGraph.register_fallback_route"></a>

#### `register_fallback_route`

```python
@classmethod
def register_fallback_route(cls, src: DomainLevel, func: FallbackFunc) -> None
```

Injects a directed edge into the fallback (demotion) DAG.

@param src: The origin DomainLevel.
@param func: The coercion functor executing the maximal structural collapse.

<a id="algebra.TypeGraph.TypeGraph.get_promote_route"></a>

#### `get_promote_route`

```python
@classmethod
def get_promote_route(cls, src: DomainLevel,
                      dst: DomainLevel) -> Optional[PromoteFunc]
```

Executes an O(1) memory fetch to retrieve the exact promotion functor.

<a id="algebra.TypeGraph.TypeGraph.get_fallback_route"></a>

#### `get_fallback_route`

```python
@classmethod
def get_fallback_route(cls, src: DomainLevel) -> Optional[FallbackFunc]
```

Executes an O(1) memory fetch to retrieve the exact fallback functor.

<a id="algebra.TypeGraph.TypeGraph.RoutePromote"></a>

#### `RoutePromote`

```python
@classmethod
def RoutePromote(
        cls, src_d: DomainLevel, target_d: DomainLevel, node: AlgebraicWrapper,
        cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]
```

Primary dispatch gateway for upward type coercion.
Why: Intercepts composite topological caches to dynamically reroute the target domain 
based on the nested BaseList hierarchy, ensuring multi-variable alignment.

<a id="algebra.TypeGraph.TypeGraph.RouteFallback"></a>

#### `RouteFallback`

```python
@classmethod
def RouteFallback(
        cls, src_d: DomainLevel, node: AlgebraicWrapper,
        cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]
```

Primary dispatch gateway for downward type coercion (maximal collapse).

<a id="algebra.TypeGraph.bootstrap_type_graph"></a>

#### `bootstrap_type_graph`

```python
def bootstrap_type_graph()
```

Extracts hardcoded promote/fallback logic and registers them as functional edges.
Executes during module initialization to populate the static routing matrices.

<a id="algebra.Utility"></a>

# `Utility`

<a id="algebra.Utility.inspect"></a>

## `inspect`

<a id="algebra.Utility.os"></a>

## `os`

<a id="algebra.Utility.IntEnum"></a>

## `IntEnum`

<a id="algebra.Utility.auto"></a>

## `auto`

<a id="algebra.Utility.DebugLevel"></a>

## `DebugLevel` Objects

```python
class DebugLevel(IntEnum)
```

<a id="algebra.Utility.DebugLevel.NODEBUG"></a>

#### `NODEBUG`

<a id="algebra.Utility.DebugLevel.DEBUG_REPORT"></a>

#### `DEBUG_REPORT`

<a id="algebra.Utility.DebugLevel.DEBUG_VERBOSE"></a>

#### `DEBUG_VERBOSE`

<a id="algebra.Utility.DebugLevel.DEBUG_FULL"></a>

#### `DEBUG_FULL`

<a id="algebra.Utility.WarningLevel"></a>

## `WarningLevel` Objects

```python
class WarningLevel(IntEnum)
```

<a id="algebra.Utility.WarningLevel.INFO"></a>

#### `INFO`

<a id="algebra.Utility.WarningLevel.WARNING"></a>

#### `WARNING`

<a id="algebra.Utility.WarningLevel.ALERT"></a>

#### `ALERT`

<a id="algebra.Utility.WarningLevel.FATAL"></a>

#### `FATAL`

<a id="algebra.Utility.TRACE_STRINGS"></a>

#### `TRACE_STRINGS`

<a id="algebra.Utility.RuntimeConfig"></a>

## `RuntimeConfig` Objects

```python
class RuntimeConfig()
```

<a id="algebra.Utility.RuntimeConfig.DEBUG_LEVEL"></a>

#### `DEBUG_LEVEL`

<a id="algebra.Utility.RuntimeConfig.DEBUG_CRITICAL"></a>

#### `DEBUG_CRITICAL`

<a id="algebra.Utility.RuntimeConfig.WARNING_LEVEL"></a>

#### `WARNING_LEVEL`

<a id="algebra.Utility.SetDebugLevel"></a>

#### `SetDebugLevel`

```python
def SetDebugLevel(level: DebugLevel, critical: bool = False)
```

<a id="algebra.Utility.SetWarningLevel"></a>

#### `SetWarningLevel`

```python
def SetWarningLevel(level: WarningLevel)
```

<a id="algebra.Utility.TRACE_LOG"></a>

#### `TRACE_LOG`

```python
def TRACE_LOG(level: WarningLevel, msg: str)
```

Injects diagnostic telemetry into the execution pipeline without halting the thread.

<a id="algebra.Utility.AlgebraVerifyFail"></a>

## `AlgebraVerifyFail` Objects

```python
class AlgebraVerifyFail(Exception)
```

Exception thrown when a strict algebraic axiom or structural invariant is violated.
Why: Acts as a hard fail-safe to prevent corrupted mathematical states from propagating 
through the DAG. Captures the exact stack frame to pinpoint topological misalignments.

<a id="algebra.Utility.AlgebraVerifyFail.__init__"></a>

#### `__init__`

```python
def __init__(stack, msg, code=-1, obj=None, obj2=None, file=None, line=None)
```

<a id="algebra.Utility.AlgebraVerifyFail.__str__"></a>

#### `__str__`

```python
def __str__()
```

<a id="algebra.Utility.AlgebraVerifyFail.output_err_info"></a>

#### `output_err_info`

```python
def output_err_info(*args)
```

Prints a user-defined message prefix followed by the formatted exception context.

<a id="algebra.Utility.AlgebraVerifyFail.print_full_stack"></a>

#### `print_full_stack`

```python
def print_full_stack()
```

Unrolls the captured mathematical execution trace.
Why: Pinpoints exactly where the Deterministic Finite Automaton (DFA) logic 
broke down during deep recursive AST evaluations.

<a id="algebra.Utility.verify"></a>

#### `verify`

```python
def verify(p, code=-1, obj=None, obj2=None)
```

Asserts algebraic conditions and structural invariants.
Why: Enforces Design-by-Contract (DbC). Raises AlgebraVerifyFail with frame-metadata 
upon failure, ensuring that invalid memory states or domain conflicts crash early.

<a id="algebra.WrapperEx"></a>

# `WrapperEx`

<a id="algebra.WrapperEx.EuclideanTrait"></a>

## `EuclideanTrait`

<a id="algebra.WrapperEx.DivisionTrait"></a>

## `DivisionTrait`

<a id="algebra.WrapperEx.TraitFlags"></a>

## `TraitFlags`

<a id="algebra.WrapperEx.AlgebraicWrapper"></a>

## `AlgebraicWrapper`

<a id="algebra.WrapperEx.abstractmethod"></a>

## `abstractmethod`

<a id="algebra.WrapperEx.EuclideanWrapper"></a>

## `EuclideanWrapper` Objects

```python
class EuclideanWrapper(AlgebraicWrapper, EuclideanTrait)
```

Abstract algebraic kernel specialized for expressions belonging to a Euclidean Domain.
Why: Bridges core normalization pipelines with algebraic division-with-remainder traits, 
enforcing characteristic constraints at the type level.

<a id="algebra.WrapperEx.EuclideanWrapper.__init__"></a>

#### `__init__`

```python
def __init__()
```

<a id="algebra.WrapperEx.DivisionWrapper"></a>

## `DivisionWrapper` Objects

```python
class DivisionWrapper(AlgebraicWrapper, DivisionTrait)
```

Abstract algebraic kernel specialized for expressions belonging to a Division Ring or Field.
Why: Bridges core normalization pipelines with exact division and multiplicative inverse traits.

<a id="algebra.WrapperEx.DivisionWrapper.__init__"></a>

#### `__init__`

```python
def __init__()
```

<a id="algebra.WrapperEx.CompWrapper"></a>

## `CompWrapper` Objects

```python
class CompWrapper(AlgebraicWrapper)
```

Abstract algebraic kernel specialized for higher-level expressions exhibiting a composite topology.
Why: Bridges core pipelines with multi-component, multi-variable structural trait masks, 
mandating iterable access to internal sub-nodes.

<a id="algebra.WrapperEx.CompWrapper.__init__"></a>

#### `__init__`

```python
def __init__()
```

<a id="algebra.WrapperEx.CompWrapper.__iter__"></a>

#### `__iter__`

```python
@abstractmethod
def __iter__()
```

Mandates an iterator to traverse the internal topological DAG of the composite node.

<a id="algebra.WrapperEx.EuclideanCompWrapper"></a>

## `EuclideanCompWrapper` Objects

```python
class EuclideanCompWrapper(EuclideanWrapper, CompWrapper)
```

Abstract algebraic kernel hybridizing Euclidean domain behaviors with a composite topology.
Why: Provides the mandatory base contract and C3 MRO resolution for polynomial ring cores (POLY).

<a id="algebra.WrapperEx.EuclideanCompWrapper.__init__"></a>

#### `__init__`

```python
def __init__()
```

<a id="algebra.WrapperEx.DivisionCompWrapper"></a>

## `DivisionCompWrapper` Objects

```python
class DivisionCompWrapper(DivisionWrapper, CompWrapper)
```

Abstract algebraic kernel hybridizing field-wise division traits with a composite topology.
Why: Provides the mandatory base contract and C3 MRO resolution for rational function fraction cores (FRAC).

<a id="algebra.WrapperEx.DivisionCompWrapper.__init__"></a>

#### `__init__`

```python
def __init__()
```

<a id="algebra.WrapperFlags"></a>

# `WrapperFlags`

<a id="algebra.WrapperFlags.auto"></a>

## `auto`

<a id="algebra.WrapperFlags.FlagsEnum"></a>

## `FlagsEnum`

<a id="algebra.WrapperFlags.WrapperFlags"></a>

## `WrapperFlags` Objects

```python
class WrapperFlags(FlagsEnum)
```

Orthogonal state bitmasks indicating the processing lifecycle of an AlgebraicWrapper.
Why: Acts as a bitwise finite state machine (FSM) checklist, allowing evaluation 
algorithms to short-circuit redundant normalizations or coercions in O(1) time.

<a id="algebra.WrapperFlags.WrapperFlags.UNNORMALIZED"></a>

#### `UNNORMALIZED`

<a id="algebra.WrapperFlags.WrapperFlags.UNFALLBACK"></a>

#### `UNFALLBACK`

<a id="algebra.WrapperFlags.WrapperFlags.UNSORTED"></a>

#### `UNSORTED`

<a id="algebra.WrapperFlags.WrapperFlags.UNALIGNED_FOR_VARMAP"></a>

#### `UNALIGNED_FOR_VARMAP`

